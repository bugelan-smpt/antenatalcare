<script lang="ts">
	import { learningStore } from '$lib/db/store.svelte';
	import quizData from '$lib/data/soal_kuis.json';
	import confetti from 'canvas-confetti';
	import {
		Award,
		CheckCircle2,
		Clock,
		ArrowRight,
		ArrowLeft,
		Lock,
		BookOpen
	} from 'lucide-svelte';

	const postTest = quizData.postTest;
	const questions = postTest.questions;

	let bypassGate = $state(false);

	let currentIdx = $state(0);
	let answers = $state<Record<number, string>>({});
	let isSubmitted = $state(false);
	let score = $state(0);
	let correctCount = $state(0);

	let timeLeft = $state(postTest.durationMinutes * 60);
	let timerInterval: any = null;

	$effect(() => {
		if (!isSubmitted && timeLeft > 0 && (learningStore.isReadyForPostTest || bypassGate)) {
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

		await learningStore.recordPostTest(score, answers);

		try {
			confetti({ particleCount: 80, spread: 70, origin: { y: 0.6 } });
		} catch (_) {}
	}
</script>

<div class="max-w-3xl mx-auto px-4 py-4 md:py-6 space-y-5">
	<!-- GATE: If not ready yet -->
	{#if !learningStore.isReadyForPostTest && !bypassGate && !learningStore.user.postTestDone}
		<div class="p-6 sm:p-8 rounded-3xl bg-white border border-slate-100 shadow-2xs text-center space-y-5 max-w-lg mx-auto">
			<div class="w-14 h-14 mx-auto rounded-full bg-purple-50 text-[#7458A2] flex items-center justify-center">
				<Lock class="w-7 h-7" />
			</div>

			<div class="space-y-1">
				<h2 class="text-xl font-bold text-[#2D264B]">
					Post-Test Belum Terbuka
				</h2>
				<p class="text-xs text-slate-500 max-w-xs mx-auto">
					Selesaikan materi dan kuis pada ke-8 modul pembelajaran terlebih dahulu untuk membuka evaluasi akhir.
				</p>
			</div>

			<div class="p-3.5 rounded-2xl bg-slate-50 border border-slate-100 space-y-2 text-left">
				<div class="flex items-center justify-between text-xs font-semibold text-slate-700">
					<span>Modul Selesai:</span>
					<span class="text-[#7458A2] font-bold">{learningStore.completedModulesCount} dari 8</span>
				</div>
				<div class="w-full h-1.5 rounded-full bg-slate-200 overflow-hidden">
					<div
						class="h-full bg-[#7458A2] rounded-full transition-all duration-500"
						style="width: {(learningStore.completedModulesCount / 8) * 100}%"
					></div>
				</div>
			</div>

			<div class="pt-2 flex flex-col sm:flex-row items-center justify-center gap-2.5">
				<a
					href="/modul"
					class="w-full sm:w-auto px-5 py-2.5 rounded-2xl bg-[#7458A2] hover:bg-[#654B90] text-white font-bold text-xs shadow-xs transition-all flex items-center justify-center gap-1.5"
				>
					<BookOpen class="w-4 h-4" /> Buka Modul
				</a>

				<button
					type="button"
					onclick={() => bypassGate = true}
					class="w-full sm:w-auto px-4 py-2.5 rounded-2xl bg-slate-100 hover:bg-slate-200 text-slate-600 font-medium text-xs transition-all"
				>
					Buka (Mode Penguji)
				</button>
			</div>
		</div>

	<!-- POST-TEST FORM -->
	{:else}
		<!-- Header -->
		<div class="flex flex-col sm:flex-row sm:items-center justify-between gap-3 p-5 rounded-3xl bg-white border border-slate-100 shadow-2xs">
			<div>
				<span class="text-[10px] font-bold uppercase tracking-wider text-[#7458A2] bg-[#EDE6EE] px-2.5 py-0.5 rounded-full">
					Evaluasi Akhir
				</span>
				<h1 class="text-xl font-bold text-[#2D264B] mt-1">
					Post-Test Edukasi Perinatal
				</h1>
				<p class="text-xs text-slate-500">
					20 pertanyaan pilihan ganda untuk mengukur pemahaman akhir Bunda.
				</p>
			</div>

			{#if !isSubmitted}
				<div class="flex items-center gap-1.5 self-start sm:self-auto px-3.5 py-1.5 rounded-xl bg-slate-50 border border-slate-200 text-slate-700 font-mono text-xs font-bold">
					<Clock class="w-3.5 h-3.5 text-[#7458A2]" />
					<span>{formatTime(timeLeft)}</span>
				</div>
			{/if}
		</div>

		<!-- Progress Bar -->
		{#if !isSubmitted}
			<div class="space-y-1">
				<div class="flex justify-between text-xs text-slate-500">
					<span>Pertanyaan {currentIdx + 1} dari {questions.length}</span>
					<span>{answeredCount} Terjawab</span>
				</div>
				<div class="w-full h-1.5 rounded-full bg-slate-200 overflow-hidden">
					<div
						class="h-full bg-[#7458A2] transition-all duration-300 rounded-full"
						style="width: {progressPercent}%"
					></div>
				</div>
			</div>
		{/if}

		<!-- Result Summary -->
		{#if isSubmitted}
			{@const diff = score - (learningStore.user.preTestScore || 0)}

			<div class="p-6 sm:p-8 rounded-3xl bg-white border border-slate-100 shadow-md text-center space-y-5">
				<div class="w-14 h-14 mx-auto rounded-full bg-purple-50 text-[#7458A2] flex items-center justify-center">
					<Award class="w-8 h-8" />
				</div>

				<div class="space-y-1">
					<h2 class="text-xl sm:text-2xl font-bold text-[#2D264B]">
						Selamat, Bunda Telah Menyelesaikan Post-Test!
					</h2>
					<p class="text-xs text-slate-500 max-w-sm mx-auto">
						Berikut adalah perbandingan pemahaman awal dan akhir Bunda.
					</p>
				</div>

				<!-- Comparison: Pre vs Post -->
				<div class="grid grid-cols-3 gap-2.5 p-3 rounded-2xl bg-[#EDE6EE] max-w-sm mx-auto text-center">
					<div class="p-2.5 bg-white rounded-xl shadow-2xs">
						<span class="text-[9px] font-bold text-slate-400 uppercase">Pre-Test</span>
						<div class="text-xl font-bold text-slate-700">{learningStore.user.preTestScore || 0}</div>
					</div>

					<div class="p-2.5 bg-white rounded-xl shadow-2xs border-2 border-[#7458A2]">
						<span class="text-[9px] font-bold text-[#7458A2] uppercase">Post-Test</span>
						<div class="text-xl font-bold text-[#7458A2]">{score}</div>
					</div>

					<div class="p-2.5 bg-white rounded-xl shadow-2xs">
						<span class="text-[9px] font-bold text-slate-400 uppercase">Peningkatan</span>
						<div class="text-xl font-bold text-emerald-600">
							{diff >= 0 ? `+${diff}` : diff}
						</div>
					</div>
				</div>

				<div class="pt-2 flex items-center justify-center gap-3">
					<a
						href="/dashboard"
						class="px-6 py-2.5 rounded-2xl bg-[#7458A2] hover:bg-[#654B90] text-white font-bold text-xs shadow-md transition-all"
					>
						Kembali ke Dashboard
					</a>
				</div>
			</div>
		{/if}

		<!-- Question Form -->
		{#if !isSubmitted && questions[currentIdx]}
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

				<div class="space-y-2.5">
					{#each currentQ.options as opt}
						{@const isSelected = answers[currentQ.id] === opt.id}
						<button
							type="button"
							onclick={() => selectAnswer(currentQ.id, opt.id)}
							class="w-full text-left p-3.5 rounded-2xl border transition-all flex items-center gap-3
							{isSelected
								? 'bg-purple-50/80 border-[#7458A2] ring-2 ring-purple-100 text-[#2D264B] font-medium'
								: 'bg-white border-slate-200 hover:border-purple-200 text-slate-700'}"
						>
							<span
								class="w-6 h-6 rounded-md flex items-center justify-center text-xs font-bold shrink-0
								{isSelected ? 'bg-[#7458A2] text-white' : 'bg-slate-100 text-slate-600'}"
							>
								{opt.id}
							</span>
							<span class="text-xs sm:text-sm flex-1 leading-relaxed">{opt.text}</span>
						</button>
					{/each}
				</div>

				<!-- Navigation -->
				<div class="pt-4 border-t border-slate-100 flex items-center justify-between gap-2">
					<button
						type="button"
						onclick={() => currentIdx = Math.max(0, currentIdx - 1)}
						disabled={currentIdx === 0}
						class="px-3.5 py-1.5 rounded-xl text-xs font-medium text-slate-600 bg-slate-100 hover:bg-slate-200 disabled:opacity-40 flex items-center gap-1"
					>
						<ArrowLeft class="w-3.5 h-3.5" /> Sebelumnya
					</button>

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
							class="px-4 py-2 rounded-xl text-xs font-bold text-white bg-emerald-600 hover:bg-emerald-700 shadow-xs flex items-center gap-1.5"
						>
							Selesai Post-Test <CheckCircle2 class="w-4 h-4" />
						</button>
					{/if}
				</div>
			</div>
		{/if}
	{/if}
</div>
