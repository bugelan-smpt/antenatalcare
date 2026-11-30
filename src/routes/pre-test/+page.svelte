<script lang="ts">
	import { goto } from '$app/navigation';
	import { learningStore } from '$lib/db/store.svelte';
	import quizData from '$lib/data/soal_kuis.json';
	import { Clock, CheckCircle2, ArrowRight, ArrowLeft, Award, Sparkles } from 'lucide-svelte';
	import confetti from 'canvas-confetti';

	const preTest = quizData.preTest;
	const questions = preTest.questions;

	let currentIdx = $state(0);
	let answers = $state<Record<number, string>>({});
	let isSubmitted = $state(false);
	let score = $state(0);
	let correctCount = $state(0);
	let showModal = $state(false);

	let timeLeft = $state(preTest.durationMinutes * 60);
	let timerInterval: any = null;

	$effect(() => {
		if (!isSubmitted && timeLeft > 0) {
			timerInterval = setInterval(() => {
				timeLeft--;
				if (timeLeft <= 0) {
					clearInterval(timerInterval);
					handleSubmit();
				}
			}, 1000);
		}
		return () => {
			if (timerInterval) clearInterval(timerInterval);
		};
	});

	function formatTime(seconds: number): string {
		const mins = Math.floor(seconds / 60);
		const secs = seconds % 60;
		return `${mins.toString().padStart(2, '0')}:${secs.toString().padStart(2, '0')}`;
	}

	function selectAnswer(qId: number, optId: string) {
		if (isSubmitted) return;
		answers[qId] = optId;
	}

	const answeredCount = $derived(Object.keys(answers).length);
	const progressPercent = $derived(Math.round((answeredCount / questions.length) * 100));

	async function handleSubmit() {
		if (timerInterval) clearInterval(timerInterval);

		let c = 0;
		for (const q of questions) {
			if (answers[q.id] === q.correctAnswer) {
				c++;
			}
		}
		correctCount = c;
		score = Math.round((c / questions.length) * 100);
		isSubmitted = true;
		showModal = true;

		await learningStore.recordPreTest(score, answers);

		if (score >= 70) {
			try {
				confetti({ particleCount: 70, spread: 60, origin: { y: 0.6 } });
			} catch (_) {}
		}
	}

	function goToDashboard() {
		goto('/dashboard');
	}
</script>

<div class="max-w-3xl mx-auto px-4 py-4 md:py-6 space-y-5">
	<!-- Top Bar -->
	<div class="flex flex-col sm:flex-row sm:items-center justify-between gap-3 p-5 rounded-3xl bg-white border border-slate-100 shadow-2xs">
		<div>
			<span class="text-[10px] font-bold uppercase tracking-wider text-[#7458A2] bg-[#EDE6EE] px-2.5 py-0.5 rounded-full">
				Evaluasi Awal
			</span>
			<h1 class="text-xl font-bold text-[#2D264B] mt-1">
				Pre-Test Edukasi Perinatal
			</h1>
			<p class="text-xs text-slate-500">
				10 pertanyaan awal untuk mengetahui pemahaman dasar Bunda sebelum belajar.
			</p>
		</div>

		<!-- Countdown Timer -->
		<div class="flex items-center gap-2 self-start sm:self-auto px-3.5 py-1.5 rounded-xl bg-slate-50 border border-slate-200 text-slate-700 font-mono text-xs font-bold">
			<Clock class="w-3.5 h-3.5 text-[#7458A2] animate-pulse" />
			<span>{formatTime(timeLeft)}</span>
		</div>
	</div>

	<!-- Progress Indicator -->
	<div class="space-y-1.5">
		<div class="flex justify-between text-xs text-slate-500 font-medium">
			<span>Pertanyaan {currentIdx + 1} dari {questions.length}</span>
			<span>{answeredCount} Terjawab ({progressPercent}%)</span>
		</div>
		<div class="w-full h-1.5 rounded-full bg-slate-200 overflow-hidden">
			<div
				class="h-full bg-gradient-to-r from-[#7458A2] to-[#E8658B] transition-all duration-300 rounded-full"
				style="width: {progressPercent}%"
			></div>
		</div>
	</div>

	<!-- Main Question Card -->
	{#if questions[currentIdx]}
		{@const currentQ = questions[currentIdx]}
		<div class="p-5 sm:p-7 rounded-3xl bg-white border border-slate-100 shadow-xs space-y-5">
			<div class="flex items-start gap-3">
				<span class="w-7 h-7 rounded-lg bg-purple-50 text-[#7458A2] font-bold flex items-center justify-center shrink-0 border border-purple-100 text-xs">
					{currentIdx + 1}
				</span>
				<h2 class="text-sm sm:text-base font-semibold text-slate-900 leading-snug pt-0.5">
					{currentQ.question}
				</h2>
			</div>

			<!-- Options List -->
			<div class="space-y-2.5">
				{#each currentQ.options as opt}
					{@const isSelected = answers[currentQ.id] === opt.id}
					<button
						type="button"
						onclick={() => selectAnswer(currentQ.id, opt.id)}
						disabled={isSubmitted}
						class="w-full text-left p-3.5 rounded-2xl border transition-all flex items-center gap-3
						{isSelected
							? 'bg-purple-50/80 border-[#7458A2] ring-2 ring-purple-100 text-[#2D264B] font-medium'
							: 'bg-white border-slate-200 hover:border-purple-200 text-slate-700'}"
					>
						<span
							class="w-6 h-6 rounded-md flex items-center justify-center text-xs font-bold shrink-0 transition-colors
							{isSelected ? 'bg-[#7458A2] text-white' : 'bg-slate-100 text-slate-600'}"
						>
							{opt.id}
						</span>
						<span class="text-xs sm:text-sm flex-1 leading-relaxed">
							{opt.text}
						</span>
					</button>
				{/each}
			</div>

			<!-- Nav bar -->
			<div class="pt-4 border-t border-slate-100 flex items-center justify-between gap-2">
				<button
					type="button"
					onclick={() => currentIdx = Math.max(0, currentIdx - 1)}
					disabled={currentIdx === 0}
					class="px-3.5 py-1.5 rounded-xl text-xs font-medium text-slate-600 bg-slate-100 hover:bg-slate-200 disabled:opacity-40 flex items-center gap-1"
				>
					<ArrowLeft class="w-3.5 h-3.5" /> Sebelumnya
				</button>

				<!-- Pills -->
				<div class="flex items-center gap-1 overflow-x-auto max-w-[200px] sm:max-w-xs py-1 no-scrollbar">
					{#each questions as q, qIndex}
						<button
							type="button"
							onclick={() => currentIdx = qIndex}
							class="w-6 h-6 rounded-md text-xs font-semibold shrink-0 transition-all
							{currentIdx === qIndex
								? 'bg-[#7458A2] text-white'
								: answers[q.id]
								? 'bg-purple-100 text-[#7458A2]'
								: 'bg-slate-100 text-slate-400'}"
						>
							{qIndex + 1}
						</button>
					{/each}
				</div>

				{#if currentIdx < questions.length - 1}
					<button
						type="button"
						onclick={() => currentIdx = Math.min(questions.length - 1, currentIdx + 1)}
						class="px-4 py-1.5 rounded-xl text-xs font-semibold text-white bg-[#7458A2] hover:bg-[#654B90] flex items-center gap-1"
					>
						Selanjutnya <ArrowRight class="w-3.5 h-3.5" />
					</button>
				{:else}
					<button
						type="button"
						onclick={handleSubmit}
						class="px-4 py-2 rounded-xl text-xs font-bold text-white bg-[#E8658B] hover:bg-[#D75178] shadow-xs flex items-center gap-1.5"
					>
						Selesai Pre-Test <CheckCircle2 class="w-4 h-4" />
					</button>
				{/if}
			</div>
		</div>
	{/if}
</div>

<!-- Modal Hasil Pre-Test -->
{#if showModal}
	<div class="fixed inset-0 z-50 flex items-center justify-center p-4 bg-slate-900/40 backdrop-blur-xs">
		<div class="w-full max-w-sm rounded-3xl bg-white p-6 text-center space-y-4 shadow-xl border border-purple-100">
			<div class="w-14 h-14 mx-auto rounded-full bg-purple-50 text-[#7458A2] flex items-center justify-center">
				<Award class="w-7 h-7" />
			</div>

			<div class="space-y-1">
				<h3 class="text-xl font-bold text-[#2D264B]">
					Hasil Pre-Test Bunda
				</h3>
				<p class="text-xs text-slate-500">
					Skor awal telah tersimpan di peramban Bunda.
				</p>
			</div>

			<div class="p-4 rounded-2xl bg-[#EDE6EE] text-[#5D4586] space-y-0.5">
				<div class="text-4xl font-black">
					{score}
				</div>
				<div class="text-xs font-medium text-slate-600">
					{correctCount} dari {questions.length} pertanyaan benar
				</div>
			</div>

			<p class="text-xs text-slate-500 leading-relaxed">
				Sekarang saatnya belajar santai lewat 8 modul pembelajaran yang telah disiapkan untuk Bunda.
			</p>

			<button
				type="button"
				onclick={goToDashboard}
				class="w-full py-3 px-5 rounded-2xl bg-[#7458A2] hover:bg-[#654B90] text-white font-bold text-xs shadow-md transition-all flex items-center justify-center gap-2"
			>
				Buka Dashboard Bunda
				<ArrowRight class="w-4 h-4" />
			</button>
		</div>
	</div>
{/if}
