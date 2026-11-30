import Dexie, { type Table } from 'dexie';

export interface UserProfile {
	id: string; // 'current_bunda'
	name: string;
	preTestDone: boolean;
	preTestScore: number;
	postTestDone: boolean;
	postTestScore: number;
	registeredAt: string;
	lastActive: string;
}

export interface ModuleProgress {
	moduleId: number; // 1 to 8
	videoWatched: boolean;
	slidesRead: boolean;
	quizPassed: boolean;
	quizScore: number;
	progressPercent: number; // 0 to 100
	lastAccessed: string;
}

export interface QuizHistory {
	id?: number;
	type: 'preTest' | 'quiz' | 'postTest';
	moduleId?: number;
	score: number;
	passed: boolean;
	answers: Record<string | number, string>;
	date: string;
}

export interface ActivityLog {
	id?: number;
	type: 'pre_test' | 'video' | 'slide' | 'quiz' | 'post_test';
	moduleId?: number;
	title: string;
	timestamp: string;
}

export class PerinatalDB extends Dexie {
	userProfile!: Table<UserProfile, string>;
	moduleProgress!: Table<ModuleProgress, number>;
	quizHistory!: Table<QuizHistory, number>;
	activityLogs!: Table<ActivityLog, number>;

	constructor() {
		super('PerinatalMOOC_DB');
		this.version(1).stores({
			userProfile: 'id',
			moduleProgress: 'moduleId, progressPercent, quizPassed',
			quizHistory: '++id, type, moduleId, date',
			activityLogs: '++id, type, moduleId, timestamp'
		});
	}
}

export const db = new PerinatalDB();

export async function initDefaultData() {
	if (typeof window === 'undefined') return;

	try {
		// Initialize user profile if not present
		const user = await db.userProfile.get('current_bunda');
		if (!user) {
			await db.userProfile.put({
				id: 'current_bunda',
				name: 'Bunda',
				preTestDone: false,
				preTestScore: 0,
				postTestDone: false,
				postTestScore: 0,
				registeredAt: new Date().toISOString(),
				lastActive: new Date().toISOString()
			});
		}

		// Initialize 8 modules progress if not present
		for (let i = 1; i <= 8; i++) {
			const mod = await db.moduleProgress.get(i);
			if (!mod) {
				await db.moduleProgress.put({
					moduleId: i,
					videoWatched: false,
					slidesRead: false,
					quizPassed: false,
					quizScore: 0,
					progressPercent: 0,
					lastAccessed: new Date().toISOString()
				});
			}
		}
	} catch (e) {
		console.error('Failed to initialize PerinatalDB:', e);
	}
}
