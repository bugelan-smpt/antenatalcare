<script lang="ts">
	import { page } from '$app/state';
	import { onMount } from 'svelte';
	import modulesData from '$lib/data/modules.json';
	import { learningStore } from '$lib/db/store.svelte';
	import { downloadModulePdf } from '$lib/utils/pdfGenerator';
	import {
		ArrowLeft,
		ArrowRight,
		FileText,
		Layers,
		Maximize2,
		Download,
		CheckCircle2,
		CheckSquare,
		Loader2,
		ChevronLeft,
		ChevronRight
	} from 'lucide-svelte';

	const moduleId = $derived(Number(page.params.id) || 1);
	const currentMod = $derived(modulesData.find((m) => m.id === moduleId) || modulesData[0]);

	// Gather all slide images in order
	const allSlides = $derived(
		currentMod.parts.flatMap((p) => p.slides)
	);

	// Viewer view mode: 'documentary' (vertical scroll) vs 'presentation' (slide-by-slide)
	let viewMode = $state<'documentary' | 'presentation'>('documentary');

	// Slide-by-slide state
	let currentSlideIdx = $state(0);
	let isFullscreen = $state(false);
	let presentationContainer = $state<HTMLElement | null>(null);

	// PDF Download state
	let isDownloading = $state(false);
	let downloadProgress = $state({ current: 0, total: 0 });

	// Documentary scroll tracking
	let documentaryScrollPercent = $state(0);
	let activeScrollSlide = $state(1);

	onMount(() => {
		// Mark slides read when opened, or track on scroll
		const handleScroll = () => {
			if (viewMode !== 'documentary') return;
			const scrollTotal = document.documentElement.scrollHeight - window.innerHeight;
			if (scrollTotal > 0) {
				const current = window.scrollY;
				const pct = Math.min(100, Math.round((current / scrollTotal) * 100));
				documentaryScrollPercent = pct;

				// Calculate approximate slide in view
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

		window.addEventListener('scroll', handleScroll, { passive: true });
		window.addEventListener('keydown', handleKeyDown);

		// Touch swipe gesture support for mobile
		let touchStartX = 0;
		let touchEndX = 0;

		const handleTouchStart = (e: TouchEvent) => {
			touchStartX = e.changedTouches[0].screenX;
		};

		const handleTouchEnd = (e: TouchEvent) => {
			touchEndX = e.changedTouches[0].screenX;
			if (viewMode === 'presentation') {
				if (touchStartX - touchEndX > 50) {
					// Swipe left -> Next slide
					nextSlide();
				} else if (touchEndX - touchStartX > 50) {
					// Swipe right -> Prev slide
					prevSlide();
				}
			}
		};

		window.addEventListener('touchstart', handleTouchStart, { passive: true });
		window.addEventListener('touchend', handleTouchEnd, { passive: true });

		return () => {
			window.removeEventListener('scroll', handleScroll);
			window.removeEventListener('keydown', handleKeyDown);
			window.removeEventListener('touchstart', handleTouchStart);
			window.removeEventListener('touchend', handleTouchEnd);
		};
	});

	function handleKeyDown(e: KeyboardEvent) {
		if (viewMode === 'presentation') {
			if (e.key === 'ArrowRight' || e.key === ' ') {
				nextSlide();
			} else if (e.key === 'ArrowLeft') {
				prevSlide();
			} else if (e.key === 'f' || e.key === 'F') {
				toggleFullscreen();
			}
		}
	}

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
			if (presentationContainer?.requestFullscreen) {
				presentationContainer.requestFullscreen();
				isFullscreen = true;
			}
		} else {
			if (document.exitFullscreen) {
				document.exitFullscreen();
				isFullscreen = false;
			}
		}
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

<div class="min-h-screen bg-slate-900 text-slate-100 flex flex-col">
	<!-- Sticky Control Toolbar -->
	<header class="sticky top-0 z-40 bg-slate-900/95 backdrop-blur-md border-b border-slate-800 px-4 py-2.5">
		<div class="max-w-6xl mx-auto flex flex-wrap items-center justify-between gap-3">
			<!-- Back Button & Title -->
			<div class="flex items-center gap-3">
				<a
					href="/modul/{currentMod.id}"
					class="p-2 rounded-xl bg-slate-800 hover:bg-slate-700 text-slate-300 transition-colors"
					title="Kembali ke Ringkasan Modul"
				>
					<ArrowLeft class="w-4 h-4" />
				</a>
				<div>
					<div class="flex items-center gap-2">
						<span class="text-[10px] font-bold uppercase tracking-wider text-pink-400">
							Modul {currentMod.id}
						</span>
						<span class="text-xs text-slate-500">•</span>
						<span class="text-xs text-slate-400">
							{viewMode === 'documentary' ? `Slide ${activeScrollSlide} / ${allSlides.length}` : `Slide ${currentSlideIdx + 1} / ${allSlides.length}`}
						</span>
					</div>
					<h1 class="text-sm font-bold text-white truncate max-w-[200px] sm:max-w-md">
						{currentMod.title}
					</h1>
				</div>
			</div>

			<!-- Center / Right Controls: Mode Toggle & PDF Download -->
			<div class="flex items-center gap-2">
				<!-- View Mode Toggle -->
				<div class="flex items-center p-1 rounded-xl bg-slate-800 border border-slate-700 text-xs">
					<button
						type="button"
						onclick={() => viewMode = 'documentary'}
						class="flex items-center gap-1.5 px-3 py-1.5 rounded-lg font-medium transition-all
						{viewMode === 'documentary' ? 'bg-[#7458A2] text-white shadow-xs' : 'text-slate-400 hover:text-white'}"
					>
						<FileText class="w-3.5 h-3.5" />
						<span class="hidden sm:inline">Gulir Dokumen</span>
						<span class="sm:hidden">Dokumen</span>
					</button>

					<button
						type="button"
						onclick={() => viewMode = 'presentation'}
						class="flex items-center gap-1.5 px-3 py-1.5 rounded-lg font-medium transition-all
						{viewMode === 'presentation' ? 'bg-[#7458A2] text-white shadow-xs' : 'text-slate-400 hover:text-white'}"
					>
						<Layers class="w-3.5 h-3.5" />
						<span class="hidden sm:inline">Per Halaman</span>
						<span class="sm:hidden">Slide</span>
					</button>
				</div>

				<!-- Download PDF -->
				<button
					type="button"
					onclick={handleDownloadPdf}
					disabled={isDownloading}
					class="p-2 rounded-xl bg-slate-800 hover:bg-slate-700 text-slate-300 hover:text-white transition-colors border border-slate-700 flex items-center gap-1 text-xs font-semibold disabled:opacity-50"
					title="Unduh PDF Materi"
				>
					{#if isDownloading}
						<Loader2 class="w-4 h-4 text-pink-400 animate-spin" />
					{:else}
						<Download class="w-4 h-4 text-pink-400" />
						<span class="hidden md:inline">PDF</span>
					{/if}
				</button>
			</div>
		</div>

		<!-- Scroll Progress Bar in Documentary Mode -->
		{#if viewMode === 'documentary'}
			<div class="w-full h-1 bg-slate-800 absolute bottom-0 left-0 right-0">
				<div
					class="h-full bg-gradient-to-r from-pink-500 to-rose-400 transition-all duration-150"
					style="width: {documentaryScrollPercent}%"
				></div>
			</div>
		{/if}
	</header>

	<!-- Main Content Area -->
	<div class="flex-1 flex flex-col items-center justify-center p-3 sm:p-6">
		<!-- MODE 1: DOCUMENTARY SCROLLABLE (VERTICAL FEED) -->
		{#if viewMode === 'documentary'}
			<div class="w-full max-w-4xl mx-auto space-y-6 sm:space-y-8 pb-16">
				<!-- Header Notice -->
				<div class="text-center space-y-1 pt-2">
					<span class="text-xs font-semibold uppercase tracking-wider text-pink-400">
						Tampilan Dokumenter Vertikal (Scrollable)
					</span>
					<p class="text-xs text-slate-400">
						Gulir santai ke bawah untuk membaca seluruh {allSlides.length} slide materi secara runtut seperti dokumen PDF.
					</p>
				</div>

				<!-- Vertical Slides Feed -->
				{#each allSlides as slideUrl, sIndex}
					<div class="rounded-2xl sm:rounded-3xl overflow-hidden bg-slate-800 shadow-2xl border border-slate-800/80 transition-all hover:border-slate-700">
						<!-- Slide Number Header -->
						<div class="bg-slate-800/90 px-4 py-2 flex items-center justify-between text-xs text-slate-400 border-b border-slate-700/60">
							<span class="font-medium text-slate-300">Halaman {sIndex + 1}</span>
							<span class="text-[11px] text-slate-500">{currentMod.title}</span>
						</div>

						<!-- Slide Image -->
						<img
							src={slideUrl}
							alt="Slide {sIndex + 1} - {currentMod.title}"
							loading="lazy"
							class="w-full h-auto object-contain block"
						/>
					</div>
				{/each}

				<!-- End of Documentary Callout -->
				<div class="p-6 sm:p-8 rounded-3xl bg-gradient-to-br from-slate-800 to-slate-850 border border-slate-700 text-center space-y-4">
					<div class="w-14 h-14 mx-auto rounded-full bg-emerald-500/20 text-emerald-400 flex items-center justify-center border border-emerald-500/30">
						<CheckCircle2 class="w-8 h-8" />
					</div>

					<div class="space-y-1">
						<h3 class="text-xl font-bold text-white">
							Bunda Telah Menyelesaikan Seluruh Slide Modul {currentMod.id}!
						</h3>
						<p class="text-xs sm:text-sm text-slate-400 max-w-md mx-auto">
							Progres materi telah tersimpan di LocalDB. Uji pemahaman materi ini dengan mengerjakan kuis modul.
						</p>
					</div>

					<div class="pt-2 flex flex-wrap items-center justify-center gap-3">
						<a
							href="/quiz/{currentMod.id}"
							class="inline-flex items-center gap-2 px-6 py-3 rounded-2xl bg-perinatal-pink hover:bg-pink-600 text-white font-bold text-sm shadow-md transition-all"
						>
							<CheckSquare class="w-4 h-4" />
							Kerjakan Kuis Modul {currentMod.id}
						</a>

						<a
							href="/modul"
							class="inline-flex items-center gap-2 px-5 py-3 rounded-2xl bg-slate-700 hover:bg-slate-600 text-slate-200 font-semibold text-sm transition-all"
						>
							Kembali ke Katalog Modul
						</a>
					</div>
				</div>
			</div>

		<!-- MODE 2: SLIDE-BY-SLIDE PRESENTATION -->
		{:else}
			<div
				bind:this={presentationContainer}
				class="w-full max-w-5xl mx-auto flex flex-col items-center justify-center space-y-4 py-2"
			>
				<!-- Active Slide Screen (16:9 Aspect Ratio) -->
				<div class="relative w-full rounded-2xl sm:rounded-3xl overflow-hidden bg-black shadow-2xl border border-slate-800 aspect-video flex items-center justify-center group">
					{#if allSlides[currentSlideIdx]}
						<img
							src={allSlides[currentSlideIdx]}
							alt="Slide {currentSlideIdx + 1}"
							class="w-full h-full object-contain select-none"
						/>
					{/if}

					<!-- Left Arrow Click Trigger -->
					<button
						type="button"
						onclick={prevSlide}
						disabled={currentSlideIdx === 0}
						aria-label="Slide sebelumnya"
						class="absolute left-3 top-1/2 -translate-y-1/2 p-3 rounded-full bg-slate-900/80 hover:bg-slate-900 text-white border border-slate-700 shadow-lg opacity-70 group-hover:opacity-100 transition-opacity disabled:opacity-20 disabled:cursor-not-allowed"
					>
						<ChevronLeft class="w-6 h-6" />
					</button>

					<!-- Right Arrow Click Trigger -->
					<button
						type="button"
						onclick={nextSlide}
						disabled={currentSlideIdx === allSlides.length - 1}
						aria-label="Slide selanjutnya"
						class="absolute right-3 top-1/2 -translate-y-1/2 p-3 rounded-full bg-slate-900/80 hover:bg-slate-900 text-white border border-slate-700 shadow-lg opacity-70 group-hover:opacity-100 transition-opacity disabled:opacity-20 disabled:cursor-not-allowed"
					>
						<ChevronRight class="w-6 h-6" />
					</button>

					<!-- Slide Indicator Float Badge -->
					<div class="absolute bottom-3 left-1/2 -translate-x-1/2 px-3 py-1 rounded-full bg-slate-900/80 backdrop-blur-xs text-xs font-mono font-semibold text-slate-200 border border-slate-700">
						{currentSlideIdx + 1} / {allSlides.length}
					</div>

					<!-- Fullscreen button -->
					<button
						type="button"
						onclick={toggleFullscreen}
						aria-label="Layar penuh"
						class="absolute top-3 right-3 p-2 rounded-xl bg-slate-900/80 hover:bg-slate-900 text-slate-300 hover:text-white border border-slate-700 opacity-60 group-hover:opacity-100 transition-opacity"
					>
						<Maximize2 class="w-4 h-4" />
					</button>
				</div>

				<!-- Navigation Bottom Bar -->
				<div class="w-full flex items-center justify-between gap-2 px-2">
					<button
						type="button"
						onclick={prevSlide}
						disabled={currentSlideIdx === 0}
						class="px-4 py-2 rounded-xl text-xs font-semibold bg-slate-800 hover:bg-slate-700 text-slate-300 disabled:opacity-40 flex items-center gap-1.5 transition-all"
					>
						<ChevronLeft class="w-4 h-4" /> Sebelumnya
					</button>

					<!-- Thumbnail / Page Quick Navigator -->
					<div class="flex items-center gap-1 overflow-x-auto max-w-[240px] sm:max-w-md py-1 no-scrollbar">
						{#each allSlides as _, idx}
							<button
								type="button"
								onclick={() => currentSlideIdx = idx}
								class="w-7 h-7 rounded-lg text-xs font-semibold shrink-0 transition-all
								{currentSlideIdx === idx
									? 'bg-perinatal-pink text-white ring-2 ring-pink-400'
									: 'bg-slate-800 text-slate-400 hover:bg-slate-700'}"
							>
								{idx + 1}
							</button>
						{/each}
					</div>

					{#if currentSlideIdx < allSlides.length - 1}
						<button
							type="button"
							onclick={nextSlide}
							class="px-4 py-2 rounded-xl text-xs font-semibold bg-perinatal-pink hover:bg-pink-600 text-white flex items-center gap-1.5 transition-all"
						>
							Selanjutnya <ChevronRight class="w-4 h-4" />
						</button>
					{:else}
						<a
							href="/quiz/{currentMod.id}"
							class="px-4 py-2 rounded-xl text-xs font-bold bg-emerald-600 hover:bg-emerald-700 text-white flex items-center gap-1.5 shadow-sm transition-all"
						>
							Mulai Kuis <CheckSquare class="w-4 h-4" />
						</a>
					{/if}
				</div>

				<!-- Mobile Swipe Hint -->
				<p class="text-[11px] text-slate-500 text-center">
					Tip: Geser (swipe) layar ke kiri/kanan atau gunakan tombol panah keyboard untuk berpindah slide.
				</p>
			</div>
		{/if}
	</div>
</div>
