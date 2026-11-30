<script lang="ts">
	import { page } from '$app/state';
	import { LayoutDashboard, BookOpen, CheckSquare, Award } from 'lucide-svelte';
	import { learningStore } from '$lib/db/store.svelte';

	let currentPath = $derived(page.url.pathname);
</script>

<nav class="lg:hidden fixed bottom-0 left-0 right-0 z-40 bg-white/95 backdrop-blur-lg border-t border-slate-200/80 shadow-[0_-4px_16px_rgba(0,0,0,0.04)] px-2 py-1.5">
	<div class="grid grid-cols-4 max-w-md mx-auto">
		<!-- Dashboard / Beranda -->
		<a
			href="/dashboard"
			class="flex flex-col items-center justify-center py-1 transition-all {currentPath === '/dashboard' || currentPath === '/' ? 'text-[#7458A2] font-bold scale-105' : 'text-slate-500 hover:text-slate-700'}"
		>
			<div class="p-1 rounded-xl {currentPath === '/dashboard' || currentPath === '/' ? 'bg-purple-50' : ''}">
				<LayoutDashboard class="w-5 h-5" />
			</div>
			<span class="text-[11px] mt-0.5">Beranda</span>
		</a>

		<!-- Modul Belajar -->
		<a
			href="/modul"
			class="flex flex-col items-center justify-center py-1 transition-all {currentPath.startsWith('/modul') ? 'text-[#7458A2] font-bold scale-105' : 'text-slate-500 hover:text-slate-700'}"
		>
			<div class="p-1 rounded-xl {currentPath.startsWith('/modul') ? 'bg-purple-50' : ''}">
				<BookOpen class="w-5 h-5" />
			</div>
			<span class="text-[11px] mt-0.5">Modul</span>
		</a>

		<!-- Kuis Modul -->
		<a
			href="/quiz"
			class="flex flex-col items-center justify-center py-1 transition-all {currentPath.startsWith('/quiz') ? 'text-[#7458A2] font-bold scale-105' : 'text-slate-500 hover:text-slate-700'}"
		>
			<div class="p-1 rounded-xl {currentPath.startsWith('/quiz') ? 'bg-purple-50' : ''}">
				<CheckSquare class="w-5 h-5" />
			</div>
			<span class="text-[11px] mt-0.5">Kuis</span>
		</a>

		<!-- Post-Test & Sertifikat -->
		<a
			href="/post-test"
			class="flex flex-col items-center justify-center py-1 transition-all relative {currentPath === '/post-test' ? 'text-[#7458A2] font-bold scale-105' : 'text-slate-500 hover:text-slate-700'}"
		>
			<div class="p-1 rounded-xl {currentPath === '/post-test' ? 'bg-purple-50' : ''}">
				<Award class="w-5 h-5" />
			</div>
			{#if learningStore.isReadyForPostTest && !learningStore.user.postTestDone}
				<span class="absolute top-1 right-6 w-2 h-2 rounded-full bg-emerald-500 animate-ping"></span>
				<span class="absolute top-1 right-6 w-2 h-2 rounded-full bg-emerald-500"></span>
			{/if}
			<span class="text-[11px] mt-0.5">Post-Test</span>
		</a>
	</div>
</nav>
