<script lang="ts">
	import modulesData from '$lib/data/modules.json';
	import quizData from '$lib/data/soal_kuis.json';
	import { learningStore } from '$lib/db/store.svelte';
	import { CheckSquare, CheckCircle2, AlertCircle, ArrowRight, BookOpen, Award } from 'lucide-svelte';

	const moduleQuizzes = quizData.moduleQuizzes;
</script>

<div class="max-w-5xl mx-auto px-4 py-4 md:py-6 space-y-5">
	<!-- Page Header -->
	<div class="p-5 rounded-3xl bg-white border border-slate-100 shadow-2xs space-y-1.5">
		<span class="text-[10px] font-bold uppercase tracking-wider text-[#7458A2] bg-[#EDE6EE] px-2.5 py-0.5 rounded-full">
			Kuis Pemahaman
		</span>
		<h1 class="text-xl sm:text-2xl font-bold text-[#2D264B]">
			Kuis Latihan 8 Modul
		</h1>
		<p class="text-xs text-slate-500 max-w-xl">
			Uji pemahaman Bunda dengan 5 pertanyaan santai di setiap modul. Nilai kelulusan adalah 80%.
		</p>
	</div>

	<!-- Module Quizzes List -->
	<div class="grid grid-cols-1 md:grid-cols-2 gap-3.5">
		{#each modulesData as mod}
			{@const qData = moduleQuizzes.find((mq) => mq.moduleId === mod.id)}
			{@const progress = learningStore.getModuleProgress(mod.id)}
			{@const isPassed = progress?.quizPassed}
			{@const score = progress?.quizScore || 0}

			<div class="p-4 sm:p-5 rounded-3xl bg-white border border-slate-100 hover:border-purple-200 shadow-2xs hover:shadow-sm transition-all flex flex-col justify-between space-y-3">
				<div class="space-y-2">
					<div class="flex items-center justify-between">
						<span
							class="w-8 h-8 rounded-full font-bold flex items-center justify-center text-xs"
							style="background-color: {mod.badgeBg}; color: {mod.badgeColor};"
						>
							{mod.id}
						</span>

						{#if isPassed}
							<span class="inline-flex items-center gap-1 px-2.5 py-0.5 rounded-full text-xs font-bold bg-emerald-50 text-emerald-600">
								<CheckCircle2 class="w-3.5 h-3.5" /> Lulus ({score}%)
							</span>
						{:else if score > 0}
							<span class="inline-flex items-center gap-1 px-2.5 py-0.5 rounded-full text-xs font-bold bg-amber-50 text-amber-600">
								<AlertCircle class="w-3.5 h-3.5" /> Belum Lulus ({score}%)
							</span>
						{:else}
							<span class="text-[10px] font-medium text-slate-400 bg-slate-100 px-2 py-0.5 rounded-full">
								Belum Diambil
							</span>
						{/if}
					</div>

					<div>
						<span class="text-[10px] font-bold uppercase tracking-wider text-slate-400">
							Modul {mod.id}
						</span>
						<h3 class="text-sm font-bold text-slate-800 leading-snug">
							{mod.title}
						</h3>
					</div>

					<p class="text-xs text-slate-500">
						{qData?.questions?.length || 5} pertanyaan pilihan ganda
					</p>
				</div>

				<div class="pt-2.5 border-t border-slate-100 flex items-center justify-between gap-2">
					<a
						href="/modul/{mod.id}/detail"
						class="text-xs font-semibold text-slate-500 hover:text-[#7458A2] flex items-center gap-1"
					>
						<BookOpen class="w-3.5 h-3.5 text-[#7458A2]" />
						Lihat Materi
					</a>

					<a
						href="/quiz/{mod.id}"
						class="px-4 py-2 rounded-xl text-xs font-bold text-white shadow-2xs transition-all flex items-center gap-1.5
						{isPassed
							? 'bg-slate-700 hover:bg-slate-800'
							: 'bg-[#7458A2] hover:bg-[#654B90]'}"
					>
						{isPassed ? 'Ulangi Kuis' : 'Mulai Kuis'}
						<ArrowRight class="w-3.5 h-3.5" />
					</a>
				</div>
			</div>
		{/each}
	</div>

	<!-- Post-Test Callout -->
	<div class="p-5 sm:p-6 rounded-3xl bg-[#EDE6EE] text-[#2D264B] flex flex-col sm:flex-row sm:items-center justify-between gap-4">
		<div class="space-y-0.5 max-w-lg">
			<div class="flex items-center gap-1.5 text-xs font-bold text-[#7458A2]">
				<Award class="w-4 h-4" />
				<span>Evaluasi Kelulusan Akhir</span>
			</div>
			<h3 class="text-base sm:text-lg font-bold">Siap Menuju Post-Test?</h3>
			<p class="text-xs text-slate-600">
				Setelah semua modul selesai dipelajari, ikuti Post-Test untuk mengukur peningkatan pemahaman Bunda.
			</p>
		</div>

		<a
			href="/post-test"
			class="px-5 py-2.5 rounded-2xl bg-[#7458A2] hover:bg-[#654B90] text-white font-bold text-xs shrink-0 flex items-center justify-center gap-2 shadow-xs transition-all"
		>
			Buka Post-Test <ArrowRight class="w-4 h-4" />
		</a>
	</div>
</div>
