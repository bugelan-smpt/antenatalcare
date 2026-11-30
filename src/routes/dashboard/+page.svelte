<script lang="ts">
	import { learningStore } from '$lib/db/store.svelte';
	import modulesData from '$lib/data/modules.json';
	import {
		ArrowRight,
		BookOpen,
		CheckCircle2,
		Sparkles,
		Award,
		Activity,
		ChevronRight,
		Heart,
		Baby,
		Stethoscope,
		ShieldAlert,
		CalendarCheck,
		Apple,
		Smile,
		User
	} from 'lucide-svelte';

	// Icon mapping for each of the 8 modules
	const moduleIcons: Record<number, any> = {
		1: Baby,
		2: Apple,
		3: Heart,
		4: ShieldAlert,
		5: Stethoscope,
		6: CalendarCheck,
		7: Smile,
		8: Sparkles
	};

	const activeMod = $derived(
		modulesData.find((m) => m.id === learningStore.nextActiveModuleId) || modulesData[0]
	);
	const activeModProgress = $derived(learningStore.getModuleProgress(activeMod.id));
</script>

<div class="max-w-6xl mx-auto px-4 py-4 md:py-6 space-y-6">
	<!-- Page Heading -->
	<div class="flex items-center justify-between">
		<h1 class="text-2xl font-bold text-[#2D264B] tracking-tight">
			Dashboard
		</h1>
		<div class="flex items-center gap-2 text-xs text-slate-500">
			<span class="w-2 h-2 rounded-full bg-emerald-500"></span>
			<span>Bunda Pembelajar</span>
		</div>
	</div>

	<!-- 1. Banner Card: "Selamat Datang, Bunda! Mari belajar untuk kesehatan ibu dan bayi." -->
	<section class="relative overflow-hidden rounded-3xl bg-[#EDE6EE] border border-purple-100 p-6 sm:p-8">
		<div class="relative z-10 flex flex-col sm:flex-row items-center justify-between gap-6">
			<div class="space-y-1.5 text-center sm:text-left">
				<h2 class="text-xl sm:text-2xl lg:text-3xl font-extrabold text-[#5D4586] tracking-tight">
					Selamat Datang, Bunda!
				</h2>
				<p class="text-xs sm:text-sm text-slate-600 max-w-md">
					Mari belajar untuk kesehatan ibu dan bayi.
				</p>
			</div>

			<!-- Mother Graphic / Illustration Container -->
			<div class="shrink-0 flex items-center justify-center">
				<div class="w-20 h-20 sm:w-24 sm:h-24 rounded-full bg-white/70 border-2 border-white shadow-xs flex items-center justify-center text-[#7458A2]">
					<Baby class="w-10 h-10 text-[#7458A2]" />
				</div>
			</div>
		</div>
	</section>

	<!-- MOBILE FEATURED MODULE HIGHLIGHT (Matches Mobile Screen on Mockup) -->
	<div class="block md:hidden">
		<div class="p-5 rounded-3xl bg-white border border-pink-100 shadow-sm space-y-3">
			<div class="flex items-center justify-between">
				<div>
					<span class="text-[10px] font-bold uppercase tracking-wider text-slate-400">
						Modul {activeMod.id}
					</span>
					<h3 class="text-base font-bold text-[#7458A2]">
						{activeMod.title}
					</h3>
					<p class="text-xs text-slate-500 mt-0.5 line-clamp-2">
						{activeMod.description}
					</p>
				</div>
				<div class="w-14 h-14 rounded-full bg-pink-50 text-[#E8658B] flex items-center justify-center shrink-0 ml-3">
					<Heart class="w-7 h-7" />
				</div>
			</div>

			<a
				href="/modul/{activeMod.id}"
				class="w-full py-3 rounded-2xl bg-[#E8658B] hover:bg-[#D75178] text-white font-bold text-xs shadow-md shadow-pink-200 flex items-center justify-center gap-2 transition-all"
			>
				<span>Mulai Belajar</span>
				<ArrowRight class="w-4 h-4" />
			</a>
		</div>
	</div>

	<!-- 2. Modul Pembelajaran Grid (Matches Laptop Mockup Horizontal Carousel/Grid) -->
	<section class="space-y-3">
		<div class="flex items-center justify-between">
			<h3 class="text-base sm:text-lg font-bold text-[#2D264B]">
				Modul Pembelajaran
			</h3>
			<a href="/modul" class="text-xs font-semibold text-[#7458A2] hover:underline">
				Lihat Semua →
			</a>
		</div>

		<!-- Grid of pastel cards matching mockup -->
		<div class="grid grid-cols-2 sm:grid-cols-4 lg:grid-cols-8 gap-3">
			{#each modulesData as mod}
				{@const progress = learningStore.getModuleProgress(mod.id)}
				{@const isCompleted = progress?.progressPercent === 100}
				{@const ModIcon = moduleIcons[mod.id] || BookOpen}

				<a
					href="/modul/{mod.id}"
					class="p-3 sm:p-3.5 rounded-2xl bg-white border border-slate-100 hover:border-purple-200 hover:shadow-md transition-all flex flex-col items-center text-center justify-between group space-y-2"
				>
					<!-- Circle Badge -->
					<div
						class="w-12 h-12 rounded-full flex items-center justify-center shadow-xs transition-transform group-hover:scale-105"
						style="background-color: {mod.badgeBg}; color: {mod.badgeColor};"
					>
						<ModIcon class="w-5 h-5" />
					</div>

					<!-- Text -->
					<div class="space-y-0.5 min-w-0">
						<span class="text-[10px] font-bold block" style="color: {mod.badgeColor}">
							Modul {mod.id}
						</span>
						<h4 class="text-xs font-semibold text-slate-800 line-clamp-2 leading-tight group-hover:text-[#7458A2]">
							{mod.title}
						</h4>
					</div>

					<!-- Mini Completion Check -->
					<div class="pt-1">
						{#if isCompleted}
							<CheckCircle2 class="w-3.5 h-3.5 text-emerald-500" />
						{:else}
							<div class="w-1.5 h-1.5 rounded-full bg-slate-200"></div>
						{/if}
					</div>
				</a>
			{/each}
		</div>
	</section>

	<!-- 3. Progress Belajar Card (Matches Laptop Mockup Bottom Box) -->
	<section class="space-y-2">
		<h3 class="text-base font-bold text-[#2D264B]">
			Progress Belajar
		</h3>

		<div class="p-5 sm:p-6 rounded-3xl bg-white border border-slate-100 shadow-xs flex flex-col sm:flex-row sm:items-center justify-between gap-4">
			<div class="flex items-center gap-4 sm:gap-6 flex-1">
				<!-- Circular Ring "60%" in Mockup -->
				<div class="relative w-16 h-16 shrink-0 flex items-center justify-center">
					<svg class="w-16 h-16 -rotate-90" viewBox="0 0 36 36">
						<path
							class="text-slate-100"
							stroke-width="3"
							stroke="currentColor"
							fill="none"
							d="M18 2.0845 a 15.9155 15.9155 0 0 1 0 31.831 a 15.9155 15.9155 0 0 1 0 -31.831"
						/>
						<path
							class="text-emerald-500 transition-all duration-700 ease-out"
							stroke-width="3"
							stroke-dasharray="{learningStore.overallProgress}, 100"
							stroke-linecap="round"
							stroke="currentColor"
							fill="none"
							d="M18 2.0845 a 15.9155 15.9155 0 0 1 0 31.831 a 15.9155 15.9155 0 0 1 0 -31.831"
						/>
					</svg>
					<span class="absolute text-sm font-extrabold text-slate-800">
						{learningStore.overallProgress}%
					</span>
				</div>

				<!-- Horizontal progress indicator -->
				<div class="flex-1 space-y-1.5 max-w-md hidden sm:block">
					<div class="flex items-center justify-between text-xs text-slate-500">
						<span>Capaian 8 Modul</span>
						<span class="font-medium">{learningStore.completedModulesCount} Selesai</span>
					</div>
					<div class="w-full h-2 rounded-full bg-slate-100 overflow-hidden">
						<div
							class="h-full bg-gradient-to-r from-emerald-400 to-[#7458A2] rounded-full transition-all duration-500"
							style="width: {learningStore.overallProgress}%"
						></div>
					</div>
				</div>
			</div>

			<!-- Button "Lanjutkan Belajar" in Purple (Matches Mockup) -->
			<div class="flex items-center gap-3">
				<a
					href="/modul/{learningStore.nextActiveModuleId}"
					class="w-full sm:w-auto px-6 py-3 rounded-2xl bg-[#7458A2] hover:bg-[#654B90] text-white font-bold text-xs sm:text-sm shadow-md shadow-purple-200 transition-all flex items-center justify-center gap-2"
				>
					<span>Lanjutkan Belajar</span>
					<ArrowRight class="w-4 h-4" />
				</a>
			</div>
		</div>
	</section>

	<!-- 4. Quick List View (Matches Vertical Mobile List with Chevrons `>`) -->
	<section class="space-y-2">
		<div class="flex items-center justify-between">
			<h3 class="text-sm font-bold text-slate-600">
				Daftar Materi Modul
			</h3>
			<span class="text-xs text-slate-400">{modulesData.length} Modul</span>
		</div>

		<div class="divide-y divide-slate-100 rounded-2xl bg-white border border-slate-100 shadow-2xs overflow-hidden">
			{#each modulesData as mod}
				{@const progress = learningStore.getModuleProgress(mod.id)}
				{@const pPercent = progress ? progress.progressPercent : 0}

				<a
					href="/modul/{mod.id}"
					class="p-3.5 sm:p-4 flex items-center justify-between hover:bg-slate-50/80 transition-colors group"
				>
					<div class="flex items-center gap-3 min-w-0">
						<div
							class="w-8 h-8 rounded-full flex items-center justify-center text-xs font-bold shrink-0"
							style="background-color: {mod.badgeBg}; color: {mod.badgeColor};"
						>
							{mod.id}
						</div>
						<div class="min-w-0">
							<h4 class="text-xs sm:text-sm font-semibold text-slate-800 truncate group-hover:text-[#7458A2]">
								{mod.title}
							</h4>
							<span class="text-[11px] text-slate-400">
								{pPercent}% Selesai • {mod.totalSlideCount} Slide
							</span>
						</div>
					</div>

					<div class="flex items-center gap-2">
						{#if pPercent === 100}
							<CheckCircle2 class="w-4 h-4 text-emerald-500" />
						{/if}
						<ChevronRight class="w-4 h-4 text-slate-300 group-hover:text-[#7458A2] group-hover:translate-x-0.5 transition-all" />
					</div>
				</a>
			{/each}
		</div>
	</section>
</div>
