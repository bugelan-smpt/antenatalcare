<script lang="ts">
	import { learningStore } from '$lib/db/store.svelte';
	import { ArrowRight, BookOpen, Heart, ShieldCheck, Sparkles, CalendarCheck, Baby } from 'lucide-svelte';
	import modulesData from '$lib/data/modules.json';
	import TeamProfiles from '$lib/components/TeamProfiles.svelte';
</script>

<div class="max-w-5xl mx-auto px-4 py-6 md:py-10 space-y-8 md:space-y-12">
	<!-- Hero Section: Warm, Friendly, Reassuring for Bunda -->
	<section class="relative overflow-hidden rounded-3xl bg-gradient-to-br from-[#F5EFF8] via-white to-[#FDF2F5] border border-pink-100/80 p-6 sm:p-10 shadow-xs">
		<div class="relative z-10 grid grid-cols-1 lg:grid-cols-12 gap-8 items-center">
			<div class="lg:col-span-7 space-y-4">
				<div class="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-[#EDE6EE] text-[#7458A2] text-xs font-semibold">
					<Heart class="w-3.5 h-3.5 fill-[#7458A2]" />
					<span>Sahabat Belajar Bunda</span>
				</div>

				<h1 class="text-3xl sm:text-4xl font-black text-[#2D264B] tracking-tight leading-tight">
					Ruang Belajar Nyaman untuk <span class="text-[#7458A2]">Bunda</span> & <span class="text-[#E8658B]">si Kecil</span>
				</h1>

				<p class="text-slate-600 text-sm sm:text-base leading-relaxed">
					Selamat datang, Bunda. Di sini kita belajar bersama tentang perjalanan kehamilan yang sehat, persiapan persalinan yang tenang, hingga cara merawat buah hati tercinta dengan penuh kasih.
				</p>

				<!-- CTA Buttons -->
				<div class="pt-2 flex flex-wrap items-center gap-3">
					{#if learningStore.isLoaded && learningStore.user.preTestDone}
						<a
							href="/dashboard"
							class="w-full sm:w-auto inline-flex items-center justify-center gap-2 px-6 py-3.5 rounded-2xl bg-[#7458A2] hover:bg-[#654B90] text-white font-bold text-sm shadow-md shadow-purple-200 transition-all"
						>
							Lanjutkan Belajar di Dashboard
							<ArrowRight class="w-4 h-4" />
						</a>
					{:else}
						<a
							href="/pre-test"
							class="w-full sm:w-auto inline-flex items-center justify-center gap-2 px-6 py-3.5 rounded-2xl bg-[#E8658B] hover:bg-[#D75178] text-white font-bold text-sm shadow-md shadow-pink-200 transition-all"
						>
							Ikuti Kuis Awal (Pre-Test)
							<ArrowRight class="w-4 h-4" />
						</a>
					{/if}

					<a
						href="/modul"
						class="w-full sm:w-auto inline-flex items-center justify-center gap-2 px-5 py-3.5 rounded-2xl bg-white hover:bg-slate-50 text-slate-700 font-semibold text-sm border border-slate-200 shadow-2xs transition-all"
					>
						<BookOpen class="w-4 h-4 text-[#7458A2]" />
						Lihat 8 Modul
					</a>
				</div>
			</div>

			<!-- Visual Illustration Box (No Emojis, Clean Lucide Icons) -->
			<div class="lg:col-span-5 flex justify-center">
				<div class="w-full max-w-sm rounded-3xl bg-white p-6 shadow-sm border border-purple-100 text-center space-y-4">
					<div class="w-24 h-24 mx-auto rounded-full bg-gradient-to-tr from-[#7458A2] to-[#E8658B] flex items-center justify-center text-white shadow-md">
						<Baby class="w-12 h-12" />
					</div>

					<div>
						<h3 class="text-base font-bold text-slate-800">Edukasi Perinatal Terpadu</h3>
						<p class="text-xs text-slate-500 mt-0.5">
							Kemenkes Poltekkes Tasikmalaya
						</p>
					</div>

					<div class="grid grid-cols-2 gap-2 text-left pt-2 border-t border-slate-100">
						<div class="p-2.5 rounded-2xl bg-purple-50/60 text-xs">
							<span class="block text-slate-400 text-[10px] uppercase font-bold">Materi</span>
							<strong class="text-[#7458A2] font-semibold">8 Modul Lengkap</strong>
						</div>
						<div class="p-2.5 rounded-2xl bg-pink-50/60 text-xs">
							<span class="block text-slate-400 text-[10px] uppercase font-bold">Media</span>
							<strong class="text-[#E8658B] font-semibold">Slide, Video & Kuis</strong>
						</div>
					</div>
				</div>
			</div>
		</div>
	</section>

	<!-- 3 Langkah Sederhana untuk Bunda -->
	<section class="space-y-4">
		<div class="text-center max-w-xl mx-auto space-y-1">
			<h2 class="text-xl sm:text-2xl font-bold text-[#2D264B]">
				Tiga Langkah Mudah Belajar
			</h2>
			<p class="text-slate-500 text-xs sm:text-sm">
				Materi disusun praktis dan ringkas agar Bunda bisa belajar kapan saja dengan santai.
			</p>
		</div>

		<div class="grid grid-cols-1 sm:grid-cols-3 gap-4">
			<!-- Langkah 1 -->
			<div class="p-5 rounded-3xl bg-white border border-slate-200/80 shadow-2xs space-y-2.5 hover:border-purple-200 transition-all">
				<div class="w-10 h-10 rounded-2xl bg-pink-50 text-[#E8658B] flex items-center justify-center font-bold">
					<Heart class="w-5 h-5" />
				</div>
				<h3 class="text-sm font-bold text-slate-800">1. Kehamilan Sehat</h3>
				<p class="text-xs text-slate-500 leading-relaxed">
					Pelajari nutrisi bergizi, perubahan tubuh, dan tanda bahaya yang perlu diwaspadai sejak trimester pertama.
				</p>
			</div>

			<!-- Langkah 2 -->
			<div class="p-5 rounded-3xl bg-white border border-slate-200/80 shadow-2xs space-y-2.5 hover:border-purple-200 transition-all">
				<div class="w-10 h-10 rounded-2xl bg-purple-50 text-[#7458A2] flex items-center justify-center font-bold">
					<CalendarCheck class="w-5 h-5" />
				</div>
				<h3 class="text-sm font-bold text-slate-800">2. Persalinan Tenang</h3>
				<p class="text-xs text-slate-500 leading-relaxed">
					Siapkan rencana persalinan aman, pendamping siaga, dan pemeriksaan antenatal (ANC) secara berkala.
				</p>
			</div>

			<!-- Langkah 3 -->
			<div class="p-5 rounded-3xl bg-white border border-slate-200/80 shadow-2xs space-y-2.5 hover:border-purple-200 transition-all">
				<div class="w-10 h-10 rounded-2xl bg-teal-50 text-[#00A389] flex items-center justify-center font-bold">
					<Baby class="w-5 h-5" />
				</div>
				<h3 class="text-sm font-bold text-slate-800">3. Rawat si Kecil</h3>
				<p class="text-xs text-slate-500 leading-relaxed">
					Ketahui tips sukses menyusui ASI eksklusif, masa nifas yang nyaman, dan perawatan awal bayi baru lahir.
				</p>
			</div>
		</div>
	</section>

	<!-- 8 Modul Pembelajaran Ringkas -->
	<section class="space-y-4">
		<div class="flex items-center justify-between">
			<div>
				<h2 class="text-lg sm:text-xl font-bold text-[#2D264B]">
					Modul Pembelajaran
				</h2>
				<p class="text-xs text-slate-500">
					Masing-masing modul dilengkapi video panduan, slide presentasi, dan kuis pemahaman.
				</p>
			</div>
			<a href="/modul" class="text-xs font-semibold text-[#7458A2] hover:underline">
				Lihat Semua →
			</a>
		</div>

		<div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-3.5">
			{#each modulesData as mod}
				<a
					href="/modul/{mod.id}"
					class="p-4 rounded-3xl bg-white border border-slate-200/80 hover:border-purple-300 hover:shadow-md transition-all flex flex-col justify-between group space-y-3"
				>
					<div class="space-y-2">
						<div
							class="w-10 h-10 rounded-full flex items-center justify-center font-bold text-xs shadow-2xs"
							style="background-color: {mod.badgeBg}; color: {mod.badgeColor}; border: 1px solid {mod.badgeBorder};"
						>
							{mod.id}
						</div>
						<div>
							<h3 class="text-sm font-bold text-slate-800 group-hover:text-[#7458A2] transition-colors line-clamp-1">
								{mod.title}
							</h3>
							<p class="text-xs text-slate-500 mt-0.5 line-clamp-2 leading-relaxed">
								{mod.description}
							</p>
						</div>
					</div>

					<div class="pt-2 border-t border-slate-100 flex items-center justify-between text-[11px] text-slate-400">
						<span>{mod.totalSlideCount} Slide</span>
						<span class="text-[#7458A2] font-semibold group-hover:translate-x-1 transition-transform">
							Pelajari →
						</span>
					</div>
				</a>
			{/each}
		</div>
	</section>

	<!-- Callout Sederhana Pre-Test -->
	<section class="p-6 sm:p-8 rounded-3xl bg-[#EDE6EE] text-[#2D264B] shadow-2xs flex flex-col sm:flex-row sm:items-center justify-between gap-4">
		<div class="space-y-1 max-w-lg">
			<span class="text-[11px] font-bold uppercase tracking-wider text-[#7458A2]">Langkah Pertama</span>
			<h3 class="text-lg sm:text-xl font-bold">Yuk, Cek Pengetahuan Awal Bunda!</h3>
			<p class="text-xs text-slate-600">
				Ikuti kuis 10 pertanyaan santai sebelum mulai membaca modul. Tidak ada salah dan benar yang perlu dicemaskan.
			</p>
		</div>
		<div>
			<a
				href="/pre-test"
				class="inline-flex items-center justify-center gap-2 px-6 py-3 rounded-2xl bg-[#7458A2] hover:bg-[#654B90] text-white font-bold text-xs sm:text-sm shadow-md shadow-purple-200 transition-all"
			>
				Mulai Sekarang
				<ArrowRight class="w-4 h-4" />
			</a>
		</div>
	</section>

	<!-- Profile Tim Penyusun (3 Orang) -->
	<TeamProfiles />
</div>
