<script lang="ts">
	import { learningStore } from '$lib/db/store.svelte';
	import modulesData from '$lib/data/modules.json';
	import {
		Search,
		BookOpen,
		CheckCircle2,
		PlayCircle,
		FileText,
		CheckSquare,
		ArrowRight,
		ChevronRight
	} from 'lucide-svelte';

	let searchQuery = $state('');
	let selectedTab = $state<'all' | 'in_progress' | 'completed'>('all');

	const filteredModules = $derived(
		modulesData.filter((mod) => {
			const matchSearch =
				mod.title.toLowerCase().includes(searchQuery.toLowerCase()) ||
				mod.description.toLowerCase().includes(searchQuery.toLowerCase());

			if (!matchSearch) return false;

			const progress = learningStore.getModuleProgress(mod.id);
			const percent = progress?.progressPercent || 0;

			if (selectedTab === 'completed') return percent === 100;
			if (selectedTab === 'in_progress') return percent > 0 && percent < 100;
			return true;
		})
	);
</script>

<div class="max-w-5xl mx-auto px-4 py-4 md:py-6 space-y-5">
	<!-- Page Header -->
	<div class="flex flex-col sm:flex-row sm:items-center justify-between gap-3 p-5 rounded-3xl bg-white border border-slate-100 shadow-2xs">
		<div>
			<span class="text-[10px] font-bold uppercase tracking-wider text-[#7458A2] bg-[#EDE6EE] px-2.5 py-0.5 rounded-full">
				Modul Belajar
			</span>
			<h1 class="text-xl sm:text-2xl font-bold text-[#2D264B] mt-1">
				8 Modul Pembelajaran Perinatal
			</h1>
			<p class="text-xs text-slate-500 mt-0.5">
				Pilih modul untuk menonton video, membaca materi presentasi, atau mengerjakan kuis.
			</p>
		</div>

		<!-- Progres ringkas -->
		<div class="flex items-center gap-2.5 p-2.5 rounded-2xl bg-purple-50/60 border border-purple-100 self-start sm:self-auto text-xs">
			<div class="text-right">
				<div class="text-[10px] text-slate-400">Total Progres</div>
				<div class="text-base font-bold text-[#7458A2]">{learningStore.overallProgress}%</div>
			</div>
			<div class="w-8 h-8 rounded-xl bg-[#7458A2] text-white flex items-center justify-center font-bold text-xs">
				{learningStore.completedModulesCount}/8
			</div>
		</div>
	</div>

	<!-- Filter Tabs & Search -->
	<div class="flex flex-col sm:flex-row sm:items-center justify-between gap-3">
		<div class="flex items-center gap-1.5 p-1 rounded-2xl bg-slate-200/50 w-fit">
			<button
				type="button"
				onclick={() => selectedTab = 'all'}
				class="px-3 py-1 rounded-xl text-xs font-medium transition-all
				{selectedTab === 'all' ? 'bg-white text-slate-800 shadow-xs font-bold' : 'text-slate-600 hover:text-slate-800'}"
			>
				Semua ({modulesData.length})
			</button>
			<button
				type="button"
				onclick={() => selectedTab = 'in_progress'}
				class="px-3 py-1 rounded-xl text-xs font-medium transition-all
				{selectedTab === 'in_progress' ? 'bg-white text-slate-800 shadow-xs font-bold' : 'text-slate-600 hover:text-slate-800'}"
			>
				Sedang Berjalan
			</button>
			<button
				type="button"
				onclick={() => selectedTab = 'completed'}
				class="px-3 py-1 rounded-xl text-xs font-medium transition-all
				{selectedTab === 'completed' ? 'bg-white text-slate-800 shadow-xs font-bold' : 'text-slate-600 hover:text-slate-800'}"
			>
				Selesai ({learningStore.completedModulesCount})
			</button>
		</div>

		<div class="relative w-full sm:w-64">
			<Search class="w-3.5 h-3.5 text-slate-400 absolute left-3 top-1/2 -translate-y-1/2" />
			<input
				type="text"
				bind:value={searchQuery}
				placeholder="Cari modul atau topik..."
				class="w-full pl-8 pr-3 py-1.5 rounded-xl bg-white border border-slate-200 text-xs focus:outline-none focus:ring-2 focus:ring-purple-200 focus:border-[#7458A2]"
			/>
		</div>
	</div>

	<!-- Modules Grid: Clean cards with Chevrons and simple buttons -->
	<div class="grid grid-cols-1 md:grid-cols-2 gap-3.5">
		{#each filteredModules as mod}
			{@const progress = learningStore.getModuleProgress(mod.id)}
			{@const pPercent = progress ? progress.progressPercent : 0}
			{@const isCompleted = pPercent === 100}

			<div class="p-4 sm:p-5 rounded-3xl bg-white border border-slate-100 hover:border-purple-200 shadow-2xs hover:shadow-sm transition-all flex flex-col justify-between space-y-3">
				<div class="space-y-2.5">
					<div class="flex items-center justify-between">
						<div class="flex items-center gap-2.5">
							<div
								class="w-9 h-9 rounded-full flex items-center justify-center font-bold text-xs shrink-0"
								style="background-color: {mod.badgeBg}; color: {mod.badgeColor};"
							>
								{mod.id}
							</div>
							<div>
								<span class="text-[10px] font-bold uppercase tracking-wider text-slate-400">
									Modul {mod.id}
								</span>
								<h3 class="text-sm font-bold text-slate-800 leading-tight">
									{mod.title}
								</h3>
							</div>
						</div>

						{#if isCompleted}
							<span class="inline-flex items-center gap-1 px-2 py-0.5 rounded-full text-[10px] font-bold bg-emerald-50 text-emerald-600">
								<CheckCircle2 class="w-3 h-3" /> Selesai
							</span>
						{:else if pPercent > 0}
							<span class="text-[10px] font-bold px-2 py-0.5 rounded-full bg-purple-50 text-[#7458A2]">
								{pPercent}%
							</span>
						{/if}
					</div>

					<p class="text-xs text-slate-500 line-clamp-2 leading-relaxed">
						{mod.description}
					</p>

					<!-- Status pills: Video, Slide, Kuis -->
					<div class="grid grid-cols-3 gap-1.5 pt-1 text-center">
						<div class="p-1.5 rounded-xl text-[10px] flex items-center justify-center gap-1 {progress?.videoWatched ? 'bg-emerald-50 text-emerald-700 font-semibold' : 'bg-slate-50 text-slate-400'}">
							<PlayCircle class="w-3 h-3" />
							<span>Video</span>
						</div>
						<div class="p-1.5 rounded-xl text-[10px] flex items-center justify-center gap-1 {progress?.slidesRead ? 'bg-emerald-50 text-emerald-700 font-semibold' : 'bg-slate-50 text-slate-400'}">
							<FileText class="w-3 h-3" />
							<span>Slide</span>
						</div>
						<div class="p-1.5 rounded-xl text-[10px] flex items-center justify-center gap-1 {progress?.quizPassed ? 'bg-emerald-50 text-emerald-700 font-semibold' : 'bg-slate-50 text-slate-400'}">
							<CheckSquare class="w-3 h-3" />
							<span>Kuis</span>
						</div>
					</div>
				</div>

				<!-- Actions -->
				<div class="pt-2.5 border-t border-slate-100 flex items-center justify-between">
					<a
						href="/modul/{mod.id}/detail"
						class="text-xs font-semibold text-slate-500 hover:text-[#7458A2] flex items-center gap-1"
					>
						<BookOpen class="w-3.5 h-3.5 text-[#7458A2]" />
						Baca Slide
					</a>

					<a
						href="/modul/{mod.id}"
						class="px-3.5 py-1.5 rounded-xl bg-[#7458A2] hover:bg-[#654B90] text-white text-xs font-semibold flex items-center gap-1 shadow-2xs transition-all"
					>
						Buka <ChevronRight class="w-3.5 h-3.5" />
					</a>
				</div>
			</div>
		{/each}
	</div>
</div>
