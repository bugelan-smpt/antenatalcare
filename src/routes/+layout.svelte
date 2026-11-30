<script lang="ts">
	import './layout.css';
	import { onMount } from 'svelte';
	import { page } from '$app/state';
	import { learningStore } from '$lib/db/store.svelte';
	import Navbar from '$lib/components/Navbar.svelte';
	import BottomNav from '$lib/components/BottomNav.svelte';
	import Sidebar from '$lib/components/Sidebar.svelte';
	import type { LayoutProps } from './$types';

	let { children }: LayoutProps = $props();

	onMount(() => {
		learningStore.load();
	});

	// Routes that display the sidebar on desktop (lg:)
	const sidebarRoutes = ['/dashboard', '/modul', '/quiz', '/post-test'];

	const isDetailPage = $derived(page.url.pathname.includes('/detail'));

	const hasSidebar = $derived(
		sidebarRoutes.some((route) => page.url.pathname.startsWith(route)) &&
		!isDetailPage
	);
</script>

<svelte:head>
	<title>MOOC Edukasi Perinatal — Poltekkes Kemenkes Tasikmalaya</title>
	<meta name="description" content="Inovasi media edukasi digital berbasis MOOC untuk meningkatkan pengetahuan dan kesiapan ibu dalam menjalani kehamilan, persalinan, nifas, dan perawatan bayi." />
	<meta name="viewport" content="width=device-width, initial-scale=1, maximum-scale=1" />
</svelte:head>

<div class="min-h-screen bg-[#F8F9FB] text-[#2D264B] flex flex-col">
	{#if isDetailPage}
		<!-- Pure focused reader: No website header, no sidebar, no bottom nav, no footer -->
		<main class="flex-1 min-h-screen">
			{@render children()}
		</main>
	{:else if hasSidebar}
		<!-- Desktop (lg:) Fixed Sidebar: Never scrolls with content -->
		<Sidebar />

		<!-- Main Content Wrapper with lg:pl-64 offset for the fixed sidebar -->
		<div class="flex-1 flex flex-col min-w-0 min-h-screen lg:pl-64 transition-all">
			<Navbar />

			<main class="flex-1 pb-20 lg:pb-8">
				{@render children()}
			</main>

			<!-- Footer -->
			<footer class="hidden lg:block border-t border-slate-200 bg-white py-4 px-6 text-xs text-slate-500">
				<div class="max-w-6xl mx-auto flex flex-col sm:flex-row items-center justify-between gap-2">
					<div>
						<strong>MOOC Edukasi Perinatal</strong> © {new Date().getFullYear()} Kemenkes Poltekkes Tasikmalaya
					</div>
					<div>
						Peneliti: <span class="font-medium text-slate-700">Qanita Wulandara, S.ST., M.Keb.</span>
					</div>
				</div>
			</footer>

			<!-- Mobile Bottom Navigation (Only navigation on mobile screens) -->
			<BottomNav />
		</div>
	{:else}
		<!-- Default Full-Width Layout (for /, /pre-test, /modul/[id]/detail) -->
		<div class="flex-1 flex flex-col min-w-0 min-h-screen">
			<Navbar />

			<main class="flex-1 pb-20 lg:pb-8">
				{@render children()}
			</main>

			<footer class="hidden lg:block border-t border-slate-200 bg-white py-6 text-center text-xs text-slate-500">
				<div class="max-w-6xl mx-auto px-4 flex flex-col sm:flex-row items-center justify-between gap-2">
					<div>
						<strong>MOOC Edukasi Perinatal</strong> © {new Date().getFullYear()} Kemenkes Poltekkes Tasikmalaya
					</div>
					<div>
						Peneliti: <span class="font-medium text-slate-700">Qanita Wulandara, S.ST., M.Keb.</span>
					</div>
				</div>
			</footer>

			<BottomNav />
		</div>
	{/if}
</div>
