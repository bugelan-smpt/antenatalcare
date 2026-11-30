<script lang="ts">
	import { page } from '$app/state';
	import { onMount } from 'svelte';
	import modulesData from '$lib/data/modules.json';
	import { learningStore } from '$lib/db/store.svelte';
	import { downloadModulePdf } from '$lib/utils/pdfGenerator';
	import {
		ArrowLeft,
		ChevronLeft,
		ChevronRight,
		FileText,
		Layers,
		Maximize2,
		Minimize2,
		Download,
		Loader2,
		CheckSquare
	} from 'lucide-svelte';

	const moduleId = $derived(Number(page.params.id) || 1);
	const currentMod = $derived(modulesData.find((m) => m.id === moduleId) || modulesData[0]);

	// Gather all slide images in order
	const allSlides = $derived(
		currentMod.parts.flatMap((p) => p.slides)
	);

	// Viewer view mode: 'continuous' (vertical scroll) vs 'slide' (slide-by-slide)
	let viewMode = $state<'continuous' | 'slide'>('continuous');

	// Slide-by-slide state
	let currentSlideIdx = $state(0);
	let isFullscreen = $state(false);
	let containerRef = $state<HTMLElement | null>(null);

	// Continuous scroll tracking
	let activeScrollSlide = $state(1);

	// PDF Download state
	let isDownloading = $state(false);

	onMount(() => {
		const handleScroll = () => {
			if (viewMode !== 'continuous') return;
			const scrollTotal = document.documentElement.scrollHeight - window.innerHeight;
			if (scrollTotal > 0) {
				const current = window.scrollY;
				const pct = Math.min(100, Math.round((current / scrollTotal) * 100));

				const approxIdx = Math.min(
					allSlides.length,
					Math.max(1, Math.ceil((current / scrollTotal) * allSlides.length))
				);
				activeScrollSlide = approxIdx;

				if (pct >= 85) {
					learningStore.markSlidesRead(moduleId);
				}
			}
		};

		const handleKeyDown = (e: KeyboardEvent) => {
			if (viewMode === 'slide') {
				if (e.key === 'ArrowRight' || e.key === ' ') {
					nextSlide();
				} else if (e.key === 'ArrowLeft') {
					prevSlide();
				} else if (e.key === 'f' || e.key === 'F') {
					toggleFullscreen();
				}
			}
		};

		// Mobile Touch swipe gesture
		let touchStartX = 0;
		let touchEndX = 0;

		const handleTouchStart = (e: TouchEvent) => {
			touchStartX = e.changedTouches[0].screenX;
		};

		const handleTouchEnd = (e: TouchEvent) => {
			touchEndX = e.changedTouches[0].screenX;
			if (viewMode === 'slide') {
				if (touchStartX - touchEndX > 50) {
					nextSlide();
				} else if (touchEndX - touchStartX > 50) {
					prevSlide();
				}
			}
		};

		window.addEventListener('scroll', handleScroll, { passive: true });
		window.addEventListener('keydown', handleKeyDown);
		window.addEventListener('touchstart', handleTouchStart, { passive: true });
		window.addEventListener('touchend', handleTouchEnd, { passive: true });

		const handleFsChange = () => {
			isFullscreen = !!document.fullscreenElement;
		};
		document.addEventListener('fullscreenchange', handleFsChange);

		return () => {
			window.removeEventListener('scroll', handleScroll);
			window.removeEventListener('keydown', handleKeyDown);
			window.removeEventListener('touchstart', handleTouchStart);
			window.removeEventListener('touchend', handleTouchEnd);
			document.removeEventListener('fullscreenchange', handleFsChange);
		};
	});

	function nextSlide() {
		if (currentSlideIdx < allSlides.length - 1) {
			currentSlideIdx++;
			if (currentSlideIdx >= allSlides.length - 2) {
				learningStore.markSlidesRead(moduleId);
			}
		}
	}

	function prevSlide() {
		if (currentSlideIdx > 0) {
			currentSlideIdx--;
		}
	}

	function toggleFullscreen() {
		if (!document.fullscreenElement) {
			if (containerRef?.requestFullscreen) {
				containerRef.requestFullscreen();
			} else if (document.documentElement.requestFullscreen) {
				document.documentElement.requestFullscreen();
			}
		} else {
			if (document.exitFullscreen) {
				document.exitFullscreen();
			}
		}
	}

	async function handleDownloadPdf() {
		if (isDownloading) return;
		isDownloading = true;
		try {
			await downloadModulePdf(currentMod.id, currentMod.title, allSlides);
		} catch (e) {
			console.error('Error generating PDF:', e);
		} finally {
			isDownloading = false;
		}
	}
</script>

<div
	bind:this={containerRef}
	class="min-h-screen bg-[#1E1E24] text-slate-100 flex flex-col relative select-none"
>
	<!-- Floating Minimal Top Bar (Zero obstruction, sleek PDF-reader style) -->
	<header
		class="fixed top-3 left-1/2 -translate-x-1/2 z-50 flex items-center gap-2 sm:gap-3 px-3 py-1.5 rounded-full bg-slate-900/85 backdrop-blur-md border border-white/10 shadow-xl text-white text-xs"
	>
		<!-- Exit / Back -->
		<a
			href="/modul/{currentMod.id}"
			class="p-1.5 rounded-full hover:bg-white/10 text-slate-300 hover:text-white transition-colors"
			title="Kembali ke Modul"
		>
			<ArrowLeft class="w-4 h-4" />
		</a>

		<div class="h-3.5 w-px bg-white/20"></div>

		<!-- Mode Switch: Continuous vs Slide-by-slide -->
		<div class="flex items-center gap-1 bg-black/40 p-0.5 rounded-full border border-white/10">
			<button
				type="button"
				onclick={() => viewMode = 'continuous'}
				class="flex items-center gap-1 px-2.5 py-1 rounded-full text-[11px] font-medium transition-all
				{viewMode === 'continuous' ? 'bg-[#7458A2] text-white shadow-xs' : 'text-slate-400 hover:text-white'}"
				title="Tampilan Dokumen Gulir (Continuous)"
			>
				<FileText class="w-3 h-3" />
				<span class="hidden sm:inline">Continuous</span>
			</button>

			<button
				type="button"
				onclick={() => viewMode = 'slide'}
				class="flex items-center gap-1 px-2.5 py-1 rounded-full text-[11px] font-medium transition-all
				{viewMode === 'slide' ? 'bg-[#7458A2] text-white shadow-xs' : 'text-slate-400 hover:text-white'}"
				title="Tampilan Per Halaman (Slide-by-slide)"
			>
				<Layers class="w-3 h-3" />
				<span class="hidden sm:inline">Slide</span>
			</button>
		</div>

		<div class="hidden sm:block h-3.5 w-px bg-white/20"></div>

		<!-- Page Counter (Hidden on mobile / xs screens) -->
		<span class="hidden sm:inline-block text-slate-200 font-mono text-[11px] tabular-nums px-1">
			{viewMode === 'continuous' ? `${activeScrollSlide} / ${allSlides.length}` : `${currentSlideIdx + 1} / ${allSlides.length}`}
		</span>

		<!-- PDF Download Icon -->
		<button
			type="button"
			onclick={handleDownloadPdf}
			disabled={isDownloading}
			class="p-1.5 rounded-full hover:bg-white/10 text-slate-300 hover:text-white transition-colors disabled:opacity-40"
			title="Unduh PDF"
		>
			{#if isDownloading}
				<Loader2 class="w-3.5 h-3.5 animate-spin text-pink-400" />
			{:else}
				<Download class="w-3.5 h-3.5" />
			{/if}
		</button>

		<!-- Fullscreen Toggle -->
		<button
			type="button"
			onclick={toggleFullscreen}
			class="p-1.5 rounded-full hover:bg-white/10 text-slate-300 hover:text-white transition-colors hidden sm:block"
			title="Layar Penuh"
		>
			{#if isFullscreen}
				<Minimize2 class="w-3.5 h-3.5" />
			{:else}
				<Maximize2 class="w-3.5 h-3.5" />
			{/if}
		</button>
	</header>

	<!-- MODE 1: CONTINUOUS SCROLLABLE (PDF STYLE) -->
	{#if viewMode === 'continuous'}
		<div class="w-full max-w-4xl mx-auto pt-16 pb-20 px-2 sm:px-4 space-y-4">
			{#each allSlides as slideUrl, sIndex}
				<div class="w-full rounded-lg overflow-hidden bg-white shadow-xl border border-white/5">
					<img
						src={slideUrl}
						alt="Halaman {sIndex + 1}"
						loading="lazy"
						class="w-full h-auto object-contain block"
					/>
				</div>
			{/each}

			<!-- Minimal Bottom Action -->
			<div class="pt-8 pb-4 flex items-center justify-center gap-3">
				<a
					href="/quiz/{currentMod.id}"
					class="px-6 py-2.5 rounded-xl bg-[#7458A2] hover:bg-[#654B90] text-white font-semibold text-xs shadow-md transition-all flex items-center gap-2"
				>
					<CheckSquare class="w-4 h-4" />
					<span>Kerjakan Kuis Modul {currentMod.id}</span>
				</a>
				<a
					href="/modul"
					class="px-4 py-2.5 rounded-xl bg-white/10 hover:bg-white/15 text-slate-300 text-xs font-medium transition-all"
				>
					Selesai
				</a>
			</div>
		</div>

	<!-- MODE 2: SLIDE-BY-SLIDE PRESENTATION -->
	{:else}
		<div class="flex-1 w-full h-screen flex flex-col items-center justify-center pt-12 pb-4 px-2 sm:px-6 relative">
			<!-- Active Slide Container -->
			<div class="relative w-full max-w-5xl flex-1 flex items-center justify-center">
				{#if allSlides[currentSlideIdx]}
					<img
						src={allSlides[currentSlideIdx]}
						alt="Slide {currentSlideIdx + 1}"
						class="max-h-[calc(100vh-140px)] w-auto max-w-full object-contain rounded-xl shadow-2xl"
					/>
				{/if}

				<!-- Side Navigation Arrows -->
				<button
					type="button"
					onclick={prevSlide}
					disabled={currentSlideIdx === 0}
					aria-label="Slide sebelumnya"
					class="absolute left-2 sm:left-4 top-1/2 -translate-y-1/2 p-2.5 sm:p-3.5 rounded-full bg-black/60 hover:bg-black/90 text-white backdrop-blur-xs border border-white/10 shadow-lg transition-all disabled:opacity-0 disabled:pointer-events-none"
				>
					<ChevronLeft class="w-5 h-5 sm:w-6 sm:h-6" />
				</button>

				<button
					type="button"
					onclick={nextSlide}
					disabled={currentSlideIdx === allSlides.length - 1}
					aria-label="Slide selanjutnya"
					class="absolute right-2 sm:right-4 top-1/2 -translate-y-1/2 p-2.5 sm:p-3.5 rounded-full bg-black/60 hover:bg-black/90 text-white backdrop-blur-xs border border-white/10 shadow-lg transition-all disabled:opacity-0 disabled:pointer-events-none"
				>
					<ChevronRight class="w-5 h-5 sm:w-6 sm:h-6" />
				</button>
			</div>

			<!-- Sleek Bottom Bar Controls -->
			<div class="mt-3 flex items-center justify-center gap-4">
				<button
					type="button"
					onclick={prevSlide}
					disabled={currentSlideIdx === 0}
					class="px-3 py-1.5 rounded-lg text-xs font-medium bg-white/10 hover:bg-white/15 text-slate-300 disabled:opacity-30 disabled:pointer-events-none flex items-center gap-1 transition-all"
				>
					<ChevronLeft class="w-4 h-4" />
					<span class="hidden sm:inline">Sebelumnya</span>
				</button>

				<!-- Page Dots or Mini Counter -->
				<span class="text-xs font-mono text-slate-300 tabular-nums">
					{currentSlideIdx + 1} / {allSlides.length}
				</span>

				{#if currentSlideIdx < allSlides.length - 1}
					<button
						type="button"
						onclick={nextSlide}
						class="px-3 py-1.5 rounded-lg text-xs font-medium bg-[#7458A2] hover:bg-[#654B90] text-white flex items-center gap-1 transition-all"
					>
						<span class="hidden sm:inline">Selanjutnya</span>
						<ChevronRight class="w-4 h-4" />
					</button>
				{:else}
					<a
						href="/quiz/{currentMod.id}"
						class="px-3.5 py-1.5 rounded-lg text-xs font-bold bg-emerald-600 hover:bg-emerald-500 text-white flex items-center gap-1.5 shadow-sm transition-all"
					>
						<span>Mulai Kuis</span>
						<CheckSquare class="w-3.5 h-3.5" />
					</a>
				{/if}
			</div>
		</div>
	{/if}
</div>
