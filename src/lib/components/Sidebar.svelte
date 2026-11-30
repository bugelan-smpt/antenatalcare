<script lang="ts">
	import { page } from '$app/state';
	import { learningStore } from '$lib/db/store.svelte';
	import {
		LayoutDashboard,
		BookOpen,
		CheckSquare,
		Award,
		HelpCircle,
		Sparkles,
		User
	} from 'lucide-svelte';

	let currentPath = $derived(page.url.pathname);

	const navItems = [
		{
			title: 'Dashboard',
			href: '/dashboard',
			icon: LayoutDashboard,
			exact: true
		},
		{
			title: 'Modul Pembelajaran',
			href: '/modul',
			icon: BookOpen,
			exact: false
		},
		{
			title: 'Kuis & Evaluasi',
			href: '/quiz',
			icon: CheckSquare,
			exact: false
		},
		{
			title: 'Post-Test',
			href: '/post-test',
			icon: Award,
			exact: true
		}
	];

	function isItemActive(item: typeof navItems[0]): boolean {
		if (item.exact) {
			return currentPath === item.href;
		}
		return currentPath.startsWith(item.href);
	}
</script>

<!-- Sidebar: Hidden on Mobile (<lg), FIXED on Desktop (lg:) so it never scrolls with main content -->
<aside
	class="hidden lg:flex fixed top-0 bottom-0 left-0 w-64 h-screen bg-[#7458A2] text-white flex-col justify-between z-30 shrink-0 shadow-lg overflow-y-auto no-scrollbar"
>
	<!-- Top Brand with Kemenkes Logo -->
	<div class="p-6 border-b border-white/10 shrink-0">
		<a href="/" class="flex items-center gap-2.5 group">
			<div class="w-9 h-9 rounded-xl bg-white p-1 flex items-center justify-center shrink-0 shadow-xs group-hover:scale-105 transition-transform">
				<img
					src="/images/logo-kemenkes-mark.png"
					alt="Logo Kemenkes"
					class="w-7 h-7 object-contain"
				/>
			</div>
			<div>
				<div class="text-sm font-bold tracking-tight text-white leading-tight">
					MOOC Perinatal
				</div>
				<div class="text-[10px] text-pink-200 font-medium">
					Kemenkes Poltekkes
				</div>
			</div>
		</a>
	</div>

	<!-- Navigation Menu -->
	<div class="flex-1 px-3.5 py-6 space-y-6">
		<div class="space-y-1.5">
			{#each navItems as item}
				{@const active = isItemActive(item)}
				{@const Icon = item.icon}
				<a
					href={item.href}
					class="w-full flex items-center justify-between px-4 py-3 rounded-2xl text-xs sm:text-sm font-medium transition-all group
					{active
						? 'bg-white text-[#7458A2] font-bold shadow-sm'
						: 'text-white/85 hover:text-white hover:bg-white/10'}"
				>
					<div class="flex items-center gap-3">
						<Icon
							class="w-4 h-4 transition-transform group-hover:scale-105 {active ? 'text-[#7458A2]' : 'text-white/75 group-hover:text-white'}"
						/>
						<span>{item.title}</span>
					</div>

					{#if item.href === '/post-test' && learningStore.isReadyForPostTest && !learningStore.user.postTestDone}
						<span class="w-2 h-2 rounded-full bg-emerald-300 animate-ping"></span>
					{/if}
				</a>
			{/each}
		</div>

		<!-- Subtle Progress Widget inside Sidebar -->
		<div class="p-4 rounded-2xl bg-white/10 backdrop-blur-xs text-white space-y-2 border border-white/10">
			<div class="flex items-center justify-between text-xs">
				<span class="font-medium text-white/80">Progres Belajar</span>
				<span class="font-bold text-white">{learningStore.overallProgress}%</span>
			</div>
			<div class="w-full h-1.5 rounded-full bg-white/20 overflow-hidden">
				<div
					class="h-full bg-emerald-300 rounded-full transition-all duration-500"
					style="width: {learningStore.overallProgress}%"
				></div>
			</div>
			<div class="text-[10px] text-white/70">
				{learningStore.completedModulesCount} dari 8 modul selesai
			</div>
		</div>

		<!-- Quick links -->
		<div class="space-y-1 pt-2 border-t border-white/10">
			<a
				href="/pre-test"
				class="flex items-center justify-between px-4 py-2 rounded-xl text-xs text-white/80 hover:text-white hover:bg-white/10 transition-colors"
			>
				<div class="flex items-center gap-2.5">
					<HelpCircle class="w-3.5 h-3.5 text-white/60" />
					<span>Pre-Test Awal</span>
				</div>
				{#if learningStore.user.preTestDone}
					<span class="text-[10px] font-bold text-emerald-200">
						{learningStore.user.preTestScore} pt
					</span>
				{/if}
			</a>
		</div>
	</div>

	<!-- Bottom User Badge -->
	<div class="p-4 border-t border-white/10 bg-black/10 shrink-0">
		<div class="flex items-center gap-3">
			<div class="w-9 h-9 rounded-xl bg-white/20 text-white flex items-center justify-center font-bold text-xs shrink-0">
				<User class="w-4 h-4 text-white" />
			</div>
			<div class="min-w-0">
				<div class="text-xs font-bold text-white truncate">
					{learningStore.user.name || 'Bunda'}
				</div>
				<div class="text-[10px] text-pink-200 truncate">
					Peserta Pembelajaran
				</div>
			</div>
		</div>
	</div>
</aside>
