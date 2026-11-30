<script lang="ts">
	import { page } from '$app/state';
	import quizData from '$lib/data/soal_kuis.json';
	import modulesData from '$lib/data/modules.json';
	import { learningStore } from '$lib/db/store.svelte';
	import confetti from 'canvas-confetti';
	import {
		CheckSquare,
		CheckCircle2,
		AlertCircle,
		ArrowRight,
		ArrowLeft,
		RefreshCw,
		BookOpen,
		Award,
		Sparkles
	} from 'lucide-svelte';

	const moduleId = $derived(Number(page.params.moduleId) || 1);
	const currentMod = $derived(modulesData.find((m) => m.id === moduleId) || modulesData[0]);
	const quizInfo = $derived(quizData.moduleQuizzes.find((mq) => mq.moduleId === moduleId));
	const questions = $derived(quizInfo?.questions || []);

	let answers = $state<Record<number, string>>({});
	let isSubmitted = $state(false);
	let score = $state(0);
	let correctCount = $state(0);
	let showExplanations = $state(false);

	function selectAnswer(qId: number, optId: string) {
		if (isSubmitted) return;
		answers[qId] = optId;
	}

	const answeredCount = $derived(Object.keys(answers).length);
	const isAllAnswered = $derived(answeredCount === questions.length);

	async function handleSubmit() {
		let c = 0;
		for (const q of questions) {
			if (answers[q.id] === q.correctAnswer) {
				c++;
			}
		}
		correctCount = c;
		score = Math.round((c / questions.length) * 100);
		isSubmitted = true;
		showExplanations = true;

		await learningStore.recordQuizResult(moduleId, score, answers);

		if (score >= (quizInfo?.passingScore || 80)) {
			try {
				confetti({ particleCount: 70, spread: 60, origin: { y: 0.6 } });
			} catch (_) {}
		}
	}

	function handleRetry() {
		answers = {};
		isSubmitted = false;
		showExplanations = false;
		score = 0;
		correctCount = 0;
	}
</script>

<div class="max-w-3xl mx-auto px-4 py-6 md:py-8 space-y-6">
	<!-- Navigation back -->
	<div class="flex items-center justify-between text-xs text-slate-500 font-medium">
		<a href="/quiz" class="flex items-center gap-1 hover:text-perinatal-navy">
			<ArrowLeft class="w-3.5 h-3.5" /> Kembali ke Daftar Kuis
		</a>
		<a href="/modul/{moduleId}" class="flex items-center gap-1 text-perinatal-pink hover:underline">
			<BookOpen class="w-3.5 h-3.5" /> Ringkasan Modul {moduleId}
		</a>
	</div>

	<!-- Header Card -->
	<div class="p-6 rounded-3xl bg-white border border-slate-200/80 shadow-2xs space-y-2">
		<div class="flex items-center gap-2">
			<span
				class="w-7 h-7 rounded-lg font-bold flex items-center justify-center text-xs"
				style="background-color: {currentMod.badgeBg}; color: {currentMod.badgeColor}; border: 1px solid {currentMod.badgeBorder};"
			>
				{currentMod.id}
			</span>
			<span class="text-xs font-semibold text-slate-500 uppercase tracking-wider">
				Kuis Pemahaman Modul {currentMod.id}
			</span>
		</div>
		<h1 class="text-2xl font-extrabold text-perinatal-navy">
			{currentMod.title}
		</h1>
		<p class="text-xs sm:text-sm text-slate-500">
			Jawab {questions.length} butir pertanyaan di bawah ini. Nilai kelulusan minimal adalah {quizInfo?.passingScore || 80}%.
		</p>
	</div>

	<!-- Result Callout if submitted -->
	{#if isSubmitted}
		{@const passed = score >= (quizInfo?.passingScore || 80)}
		<div class="p-6 rounded-3xl border text-center space-y-4 shadow-sm animate-in fade-in {passed ? 'bg-emerald-50/80 border-emerald-200' : 'bg-amber-50/80 border-amber-200'}">
			<div class="w-14 h-14 mx-auto rounded-full flex items-center justify-center {passed ? 'bg-emerald-100 text-emerald-600' : 'bg-amber-100 text-amber-600'}">
				{#if passed}
					<CheckCircle2 class="w-8 h-8" />
				{:else}
					<AlertCircle class="w-8 h-8" />
				{/if}
			</div>

			<div class="space-y-1">
				<h3 class="text-2xl font-black {passed ? 'text-emerald-800' : 'text-amber-800'}">
					{passed ? 'Selamat! Bunda Lulus Kuis' : 'Belum Mencapai Nilai Kelulusan'}
				</h3>
				<p class="text-xs sm:text-sm text-slate-600">
					{correctCount} dari {questions.length} soal benar • Skor: <strong class="text-base">{score}%</strong> (Passing: {quizInfo?.passingScore || 80}%)
				</p>
			</div>

			<div class="pt-2 flex flex-wrap items-center justify-center gap-2.5">
				<button
					type="button"
					onclick={handleRetry}
					class="px-4 py-2.5 rounded-xl text-xs font-semibold bg-white border border-slate-300 hover:bg-slate-50 text-slate-700 flex items-center gap-1.5 transition-all"
				>
					<RefreshCw class="w-3.5 h-3.5" /> Ulangi Kuis
				</button>

				{#if moduleId < 8}
					<a
						href="/modul/{moduleId + 1}"
						class="px-5 py-2.5 rounded-xl text-xs font-bold text-white bg-perinatal-navy hover:bg-slate-800 flex items-center gap-1.5 transition-all shadow-xs"
					>
						Lanjut ke Modul {moduleId + 1} <ArrowRight class="w-3.5 h-3.5" />
					</a>
				{:else}
					<a
						href="/post-test"
						class="px-5 py-2.5 rounded-xl text-xs font-bold text-white bg-emerald-600 hover:bg-emerald-700 flex items-center gap-1.5 transition-all shadow-xs"
					>
						Lanjut ke Post-Test <Award class="w-4 h-4" />
					</a>
				{/if}
			</div>
		</div>
	{/if}

	<!-- Questions List -->
	<div class="space-y-6">
		{#each questions as q, idx}
			{@const isAnswered = answers[q.id] !== undefined}
			{@const isCorrect = answers[q.id] === q.correctAnswer}

			<div class="p-6 rounded-3xl bg-white border border-slate-200/80 shadow-2xs space-y-4">
				<div class="flex items-start gap-3">
					<span class="w-7 h-7 rounded-lg bg-pink-50 text-perinatal-pink font-bold flex items-center justify-center text-xs shrink-0 border border-pink-100">
						{idx + 1}
					</span>
					<h2 class="text-sm sm:text-base font-semibold text-slate-800 leading-snug pt-0.5">
						{q.question}
					</h2>
				</div>

				<!-- Options -->
				<div class="space-y-2.5">
					{#each q.options as opt}
						{@const isSelected = answers[q.id] === opt.id}
						{@const isThisCorrect = q.correctAnswer === opt.id}

						<button
							type="button"
							onclick={() => selectAnswer(q.id, opt.id)}
							disabled={isSubmitted}
							class="w-full text-left p-3.5 rounded-2xl border text-xs sm:text-sm flex items-center gap-3 transition-all
							{isSubmitted
								? isThisCorrect
									? 'bg-emerald-50 border-emerald-300 text-emerald-900 font-medium'
									: isSelected
									? 'bg-rose-50 border-rose-300 text-rose-900'
									: 'bg-white border-slate-200 opacity-60 text-slate-600'
								: isSelected
								? 'bg-pink-50/80 border-perinatal-pink ring-2 ring-pink-200 text-perinatal-navy font-medium'
								: 'bg-white border-slate-200 hover:border-pink-200 text-slate-700'}"
						>
							<span
								class="w-6 h-6 rounded-md flex items-center justify-center text-[11px] font-bold shrink-0
								{isSubmitted
									? isThisCorrect
										? 'bg-emerald-600 text-white'
										: isSelected
										? 'bg-rose-500 text-white'
										: 'bg-slate-100 text-slate-400'
									: isSelected
									? 'bg-perinatal-pink text-white'
									: 'bg-slate-100 text-slate-600'}"
							>
								{opt.id}
							</span>
							<span class="flex-1 leading-relaxed">{opt.text}</span>
						</button>
					{/each}
				</div>

				<!-- Explanation Box (Shown after submission) -->
				{#if showExplanations && q.explanation}
					<div class="p-3.5 rounded-2xl bg-slate-50 border border-slate-200 text-xs space-y-1">
						<span class="font-bold text-slate-700 flex items-center gap-1.5">
							<Sparkles class="w-3.5 h-3.5 text-[#7458A2]" />
							Pembahasan Kunci Jawaban:
						</span>
						<p class="text-slate-600 leading-relaxed">
							{q.explanation}
						</p>
					</div>
				{/if}
			</div>
		{/each}
	</div>

	<!-- Submit Button Area -->
	{#if !isSubmitted}
		<div class="sticky bottom-16 md:bottom-6 z-20 p-4 rounded-2xl bg-white/95 backdrop-blur-md border border-slate-200 shadow-lg flex items-center justify-between gap-4">
			<div class="text-xs text-slate-500 font-medium">
				{answeredCount} dari {questions.length} soal terjawab
			</div>

			<button
				type="button"
				onclick={handleSubmit}
				disabled={!isAllAnswered}
				class="px-6 py-3 rounded-xl bg-perinatal-pink hover:bg-perinatal-pink-hover text-white text-xs sm:text-sm font-bold shadow-md transition-all disabled:opacity-40 disabled:cursor-not-allowed flex items-center gap-2"
			>
				Kirim Jawaban Kuis <CheckCircle2 class="w-4 h-4" />
			</button>
		</div>
	{/if}
</div>
