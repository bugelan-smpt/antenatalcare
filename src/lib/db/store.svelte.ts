import { db, initDefaultData, type UserProfile, type ModuleProgress, type ActivityLog } from './index';

// Svelte 5 reactive state class
class LearningStore {
	user = $state<UserProfile>({
		id: 'current_bunda',
		name: 'Bunda',
		preTestDone: false,
		preTestScore: 0,
		postTestDone: false,
		postTestScore: 0,
		registeredAt: new Date().toISOString(),
		lastActive: new Date().toISOString()
	});

	modules = $state<ModuleProgress[]>([]);
	recentLogs = $state<ActivityLog[]>([]);
	isLoaded = $state(false);

	// Calculated properties
	get overallProgress(): number {
		if (this.modules.length === 0) return 0;
		const sum = this.modules.reduce((acc, m) => acc + (m.progressPercent || 0), 0);
		return Math.round(sum / 8);
	}

	get completedModulesCount(): number {
		return this.modules.filter((m) => m.progressPercent === 100).length;
	}

	get isReadyForPostTest(): boolean {
		return this.completedModulesCount === 8;
	}

	get nextActiveModuleId(): number {
		const unfinished = this.modules.find((m) => m.progressPercent < 100);
		return unfinished ? unfinished.moduleId : 1;
	}

	async load() {
		if (typeof window === 'undefined') return;
		await initDefaultData();

		try {
			const u = await db.userProfile.get('current_bunda');
			if (u) this.user = u;

			const mList = await db.moduleProgress.toArray();
			this.modules = mList.sort((a, b) => a.moduleId - b.moduleId);

			const logs = await db.activityLogs.orderBy('id').reverse().limit(5).toArray();
			this.recentLogs = logs;

			this.isLoaded = true;
		} catch (err) {
			console.error('Error loading LearningStore:', err);
		}
	}

	async recordPreTest(score: number, answers: Record<string | number, string>) {
		this.user.preTestDone = true;
		this.user.preTestScore = score;
		this.user.lastActive = new Date().toISOString();

		await db.userProfile.put($state.snapshot(this.user));
		await db.quizHistory.add({
			type: 'preTest',
			score,
			passed: score >= 70,
			answers,
			date: new Date().toISOString()
		});
		await this.addLog('pre_test', undefined, `Menyelesaikan Pre-Test dengan skor ${score}/100`);
		await this.load();
	}

	async recordPostTest(score: number, answers: Record<string | number, string>) {
		this.user.postTestDone = true;
		this.user.postTestScore = score;
		this.user.lastActive = new Date().toISOString();

		await db.userProfile.put($state.snapshot(this.user));
		await db.quizHistory.add({
			type: 'postTest',
			score,
			passed: score >= 75,
			answers,
			date: new Date().toISOString()
		});
		await this.addLog('post_test', undefined, `Menyelesaikan Post-Test dengan skor ${score}/100`);
		await this.load();
	}

	async markVideoWatched(moduleId: number) {
		const mod = this.modules.find((m) => m.moduleId === moduleId);
		if (mod && !mod.videoWatched) {
			mod.videoWatched = true;
			this.recalculateModuleProgress(mod);
			await db.moduleProgress.put($state.snapshot(mod));
			await this.addLog('video', moduleId, `Menonton video pengantar Modul ${moduleId}`);
		}
	}

	async markSlidesRead(moduleId: number) {
		const mod = this.modules.find((m) => m.moduleId === moduleId);
		if (mod && !mod.slidesRead) {
			mod.slidesRead = true;
			this.recalculateModuleProgress(mod);
			await db.moduleProgress.put($state.snapshot(mod));
			await this.addLog('slide', moduleId, `Membaca materi slide Modul ${moduleId}`);
		}
	}

	async recordQuizResult(moduleId: number, score: number, answers: Record<string | number, string>) {
		const mod = this.modules.find((m) => m.moduleId === moduleId);
		if (mod) {
			const passed = score >= 80;
			mod.quizScore = Math.max(mod.quizScore || 0, score);
			if (passed) mod.quizPassed = true;
			this.recalculateModuleProgress(mod);

			await db.moduleProgress.put($state.snapshot(mod));
			await db.quizHistory.add({
				type: 'quiz',
				moduleId,
				score,
				passed,
				answers,
				date: new Date().toISOString()
			});
			await this.addLog('quiz', moduleId, `Kuis Modul ${moduleId}: Skor ${score}% (${passed ? 'Lulus' : 'Belum Lulus'})`);
			await this.load();
		}
	}

	private recalculateModuleProgress(mod: ModuleProgress) {
		// Weights: video 20%, slides 40%, quiz 40%
		let p = 0;
		if (mod.videoWatched) p += 20;
		if (mod.slidesRead) p += 40;
		if (mod.quizPassed) p += 40;
		mod.progressPercent = p;
		mod.lastAccessed = new Date().toISOString();
	}

	async addLog(type: ActivityLog['type'], moduleId: number | undefined, title: string) {
		await db.activityLogs.add({
			type,
			moduleId,
			title,
			timestamp: new Date().toISOString()
		});
		const logs = await db.activityLogs.orderBy('id').reverse().limit(5).toArray();
		this.recentLogs = logs;
	}

	getModuleProgress(id: number): ModuleProgress | undefined {
		return this.modules.find((m) => m.moduleId === id);
	}

	async resetAll() {
		await db.delete();
		window.location.reload();
	}
}

export const learningStore = new LearningStore();
