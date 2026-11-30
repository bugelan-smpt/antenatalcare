<script lang="ts">
	import { page } from '$app/state';
	import modulesData from '$lib/data/modules.json';
	import { learningStore } from '$lib/db/store.svelte';
	import { downloadModulePdf } from '$lib/utils/pdfGenerator';
	import {
		Play,
		BookOpen,
		Download,
		CheckSquare,
		ArrowRight,
		ArrowLeft,
		CheckCircle2,
		FileText,
		Loader2
	} from 'lucide-svelte';

	const moduleId = $derived(Number(page.params.id) || 1);
	const currentMod = $derived(modulesData.find((m) => m.id === moduleId) || modulesData[0]);

	const allSlides = $derived(
		currentMod.parts.flatMap((p) => p.slides)
	);

	let videoElement = $state<HTMLVideoElement | null>(null);
	let isDownloading = $state(false);
	let downloadProgress = $state({ current: 0, total: 0 });

	const progress = $derived(learningStore.getModuleProgress(moduleId));

	function handleVideoTimeUpdate() {
		if (videoElement && !progress?.videoWatched) {
			const percent = (videoElement.currentTime / videoElement.duration) * 100;
			if (percent >= 70) {
				learningStore.markVideoWatched(moduleId);
			}
		}
	}

	function handleVideoEnded() {
		learningStore.markVideoWatched(moduleId);
	}

	async function handleDownloadPdf() {
		if (isDownloading) return;
		isDownloading = true;
		try {
			await downloadModulePdf(
				currentMod.id,
				currentMod.title,
				allSlides,
				(current, total) => {
					downloadProgress = { current, total };
				}
			);
		} catch (e) {
			console.error('Error generating PDF:', e);
		} finally {
			isDownloading = false;
		}
	}
</script>

<div class="max-w-4xl mx-auto px-4 py-4 md:py-6 space-y-5">
	<!-- Navigation back -->
	<div class="flex items-center justify-between text-xs text-slate-500 font-medium">
		<a href="/modul" class="flex items-center gap-1 hover:text-[#7458A2]">
			<ArrowLeft class="w-3.5 h-3.5" /> Kembali ke Katalog
		</a>
		<span class="text-slate-400">Modul {currentMod.id} dari 8</span>
	</div>

	<!-- Module Header Card -->
	<div class="p-5 sm:p-6 rounded-3xl bg-white border border-slate-100 shadow-2xs space-y-2.5">
		<div class="flex flex-wrap items-center justify-between gap-2">
			<div class="flex items-center gap-2">
				<span
					class="w-7 h-7 rounded-xl font-bold flex items-center justify-center text-xs"
					style="background-color: {currentMod.badgeBg}; color: {currentMod.badgeColor};"
				>
					{currentMod.id}
				</span>
				<span class="text-[11px] font-semibold text-slate-500 uppercase tracking-wider">
					Modul {currentMod.id}
				</span>
			</div>

			{#if progress?.progressPercent === 100}
				<span class="inline-flex items-center gap-1 px-2.5 py-0.5 rounded-full text-xs font-bold bg-emerald-50 text-emerald-600">
					<CheckCircle2 class="w-3.5 h-3.5" /> Selesai
				</span>
			{:else}
				<span class="text-xs font-semibold px-2.5 py-0.5 rounded-full bg-purple-50 text-[#7458A2]">
					Progres: {progress?.progressPercent || 0}%
				</span>
			{/if}
		</div>

		<h1 class="text-xl sm:text-2xl font-bold text-[#2D264B]">
			{currentMod.title}
		</h1>
		<p class="text-xs sm:text-sm text-slate-500 leading-relaxed">
			{currentMod.description}
		</p>
	</div>

	<!-- Video Section -->
	<section class="space-y-2.5">
		<div class="flex items-center justify-between">
			<div class="flex items-center gap-1.5 text-xs font-bold text-slate-700">
				<Play class="w-3.5 h-3.5 text-[#7458A2] fill-[#7458A2]" />
				<span>Video Pengantar</span>
			</div>
			{#if progress?.videoWatched}
				<span class="text-[11px] font-semibold text-emerald-600 flex items-center gap-1">
					<CheckCircle2 class="w-3 h-3" /> Selesai Ditonton
				</span>
			{/if}
		</div>

		<div class="relative rounded-3xl overflow-hidden bg-slate-900 border border-slate-200 shadow-xs aspect-video flex items-center justify-center">
			<video
				bind:this={videoElement}
				src={currentMod.videoUrl}
				controls
				playsinline
				ontimeupdate={handleVideoTimeUpdate}
				onended={handleVideoEnded}
				class="w-full h-full object-contain"
			>
				<track kind="captions" />
			</video>
		</div>
	</section>

	<!-- Action Buttons -->
	<div class="grid grid-cols-1 sm:grid-cols-2 gap-3 pt-1">
		<a
			href="/modul/{currentMod.id}/detail"
			class="p-3.5 rounded-2xl bg-[#7458A2] hover:bg-[#654B90] text-white font-bold text-xs sm:text-sm shadow-md shadow-purple-200 flex items-center justify-center gap-2 transition-all"
		>
			<BookOpen class="w-4 h-4" />
			<span>Pelajari Sekarang (Slide Materi)</span>
			<ArrowRight class="w-4 h-4" />
		</a>

		<button
			type="button"
			onclick={handleDownloadPdf}
			disabled={isDownloading}
			class="p-3.5 rounded-2xl bg-white hover:bg-slate-50 text-slate-700 font-semibold text-xs sm:text-sm border border-slate-200 shadow-2xs flex items-center justify-center gap-2 transition-all disabled:opacity-60"
		>
			{#if isDownloading}
				<Loader2 class="w-4 h-4 text-[#7458A2] animate-spin" />
				<span>Mengunduh ({downloadProgress.current}/{downloadProgress.total})...</span>
			{:else}
				<Download class="w-4 h-4 text-[#7458A2]" />
				<span>Download Materi (PDF)</span>
			{/if}
		</button>
	</div>

	<!-- Subtopics & Quiz Callout -->
	<div class="p-5 rounded-3xl bg-white border border-slate-100 shadow-2xs space-y-3.5">
		<div class="flex items-center justify-between">
			<div class="flex items-center gap-2 text-xs font-bold text-slate-700">
				<FileText class="w-4 h-4 text-[#7458A2]" />
				<span>Daftar Materi Pembelajaran</span>
			</div>
			<span class="text-xs text-slate-400">{currentMod.totalSlideCount} Slide</span>
		</div>

		<div class="space-y-1.5">
			{#each currentMod.parts as part}
				<div class="p-3 rounded-2xl bg-slate-50/80 border border-slate-100 flex items-center justify-between">
					<div class="flex items-center gap-2">
						<span class="w-5 h-5 rounded-md bg-purple-100 text-[#7458A2] font-bold text-[10px] flex items-center justify-center">
							{part.partNumber}
						</span>
						<span class="text-xs font-medium text-slate-700">{part.title}</span>
					</div>
					<span class="text-xs text-slate-400">{part.slideCount} slide</span>
				</div>
			{/each}
		</div>

		<!-- Kuis shortcut -->
		<div class="p-3.5 rounded-2xl bg-[#EDE6EE] border border-purple-100 flex flex-col sm:flex-row sm:items-center justify-between gap-3">
			<div class="space-y-0.5">
				<div class="text-xs font-bold text-[#5D4586] flex items-center gap-1.5">
					<CheckSquare class="w-4 h-4" /> Kuis Pemahaman Modul {currentMod.id}
				</div>
				<p class="text-[11px] text-slate-600">
					{progress?.quizPassed ? `Bunda lulus dengan skor ${progress.quizScore}%.` : '5 soal latihan untuk menguji pemahaman materi ini.'}
				</p>
			</div>

			<a
				href="/quiz/{currentMod.id}"
				class="px-4 py-1.5 rounded-xl text-xs font-bold bg-[#7458A2] hover:bg-[#654B90] text-white shrink-0 shadow-xs flex items-center justify-center gap-1.5 transition-all"
			>
				{progress?.quizPassed ? 'Ulangi Kuis' : 'Mulai Kuis'} <ArrowRight class="w-3.5 h-3.5" />
			</a>
		</div>
	</div>

	<!-- Bottom Paging -->
	<div class="flex items-center justify-between pt-3 border-t border-slate-200 text-xs">
		{#if moduleId > 1}
			<a
				href="/modul/{moduleId - 1}"
				class="flex items-center gap-1 font-semibold text-slate-600 hover:text-[#7458A2]"
			>
				<ArrowLeft class="w-3.5 h-3.5" /> Modul Sebelumnya
			</a>
		{:else}
			<div></div>
		{/if}

		{#if moduleId < 8}
			<a
				href="/modul/{moduleId + 1}"
				class="flex items-center gap-1 font-semibold text-[#7458A2] hover:underline"
			>
				Modul Selanjutnya <ArrowRight class="w-3.5 h-3.5" />
			</a>
		{/if}
	</div>
</div>
