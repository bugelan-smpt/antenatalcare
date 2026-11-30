<script lang="ts">
	import { learningStore } from '$lib/db/store.svelte';
</script>

<header class="sticky top-0 z-40 bg-white/95 backdrop-blur-md border-b border-purple-100 shadow-2xs">
	<div class="max-w-7xl mx-auto px-4 h-16 flex items-center justify-between gap-4">
		<!-- Brand & Logo (No hamburger button on mobile) -->
		<a href="/" class="flex items-center gap-2.5 group">
			<div class="w-9 h-9 rounded-xl bg-gradient-to-tr from-teal-500 to-emerald-400 flex items-center justify-center shadow-xs text-white shrink-0 group-hover:scale-105 transition-transform">
				<svg viewBox="0 0 24 24" class="w-5 h-5 fill-current">
					<path d="M19 10.5h-5.5V5a1.5 1.5 0 0 0-3 0v5.5H5a1.5 1.5 0 0 0 0 3h5.5V19a1.5 1.5 0 0 0 3 0v-5.5H19a1.5 1.5 0 0 0 0-3z"/>
				</svg>
			</div>
			<div>
				<div class="flex items-center gap-1.5">
					<span class="text-[10px] font-semibold uppercase tracking-wider text-teal-700 bg-teal-50 px-1.5 py-0.2 rounded border border-teal-100">
						Poltekkes Kemenkes
					</span>
				</div>
				<div class="text-sm sm:text-base font-bold tracking-tight text-[#2D264B] leading-tight">
					MOOC <span class="text-[#7458A2]">Edukasi Perinatal</span>
				</div>
			</div>
		</a>

		<!-- Right side: Clean progress stat only (Bunda avatar/icon removed as requested) -->
		<div class="flex items-center gap-3">
			{#if learningStore.isLoaded && learningStore.user.preTestDone}
				<a
					href="/dashboard"
					class="flex items-center gap-2 px-3 py-1.5 rounded-full bg-purple-50 border border-purple-100 text-xs font-medium text-[#7458A2] hover:bg-purple-100 transition-colors"
				>
					<span class="w-2 h-2 rounded-full bg-emerald-500 animate-pulse"></span>
					Progres: {learningStore.overallProgress}%
				</a>
			{/if}
		</div>
	</div>
</header>
