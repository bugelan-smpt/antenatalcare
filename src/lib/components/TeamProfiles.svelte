<script lang="ts">
	import { Award, GraduationCap, CheckCircle2 } from 'lucide-svelte';

	interface TeamMember {
		name: string;
		title: string;
		role: string;
		badge: string;
		badgeClass: string;
		institution: string;
		department: string;
		photo: string;
	}

	const teamMembers: TeamMember[] = [
		{
			name: 'Qanita Wulandara, SST, M. Keb',
			title: 'Peneliti Utama & Pengembang',
			role: 'Ketua Tim Penyusun',
			badge: 'Ketua Peneliti',
			badgeClass: 'bg-purple-50 text-[#7458A2] border-purple-200',
			department: 'Dosen Jurusan Kebidanan',
			institution: 'Poltekkes Kemenkes Tasikmalaya',
			photo: '/images/penyusun/qanita-wulandara.jpg'
		},
		{
			name: 'Dede Gantini, SST, M. Keb',
			title: 'Peneliti & Kontributor Modul',
			role: 'Tim Penyusun',
			badge: 'Tim Penyusun',
			badgeClass: 'bg-teal-50 text-teal-700 border-teal-200',
			department: 'Dosen Jurusan Kebidanan',
			institution: 'Poltekkes Kemenkes Tasikmalaya',
			photo: '/images/penyusun/dede-gantini.jpg'
		},
		{
			name: 'Sariestya Rismawati, SST, M. Keb',
			title: 'Peneliti & Validasi Konten',
			role: 'Tim Penyusun',
			badge: 'Tim Penyusun',
			badgeClass: 'bg-teal-50 text-teal-700 border-teal-200',
			department: 'Dosen Jurusan Kebidanan',
			institution: 'Poltekkes Kemenkes Tasikmalaya',
			photo: '/images/penyusun/sariestya-rismawati.jpg'
		}
	];
</script>

<section class="space-y-6 pt-4">
	<!-- Section Header -->
	<div class="text-center max-w-2xl mx-auto space-y-2">
		<div class="inline-flex items-center gap-1.5 px-3 py-1 rounded-full bg-purple-50 border border-purple-100 text-[#7458A2] text-xs font-semibold">
			<GraduationCap class="w-4 h-4" />
			<span>Kredibilitas Akademik & Klinis</span>
		</div>
		<h2 class="text-xl sm:text-2xl font-bold text-[#2D264B] tracking-tight">
			Tim Penyusun MOOC Edukasi Perinatal
		</h2>
		<p class="text-xs sm:text-sm text-slate-500 leading-relaxed">
			Materi pembelajaran dikembangkan secara profesional dan berbasis bukti ilmiah oleh dosen serta praktisi kebidanan Poltekkes Kemenkes Tasikmalaya.
		</p>
	</div>

	<!-- 3 Team Profile Cards Grid -->
	<div class="grid grid-cols-1 md:grid-cols-3 gap-5 sm:gap-6">
		{#each teamMembers as member}
			<div
				class="p-6 rounded-3xl bg-white border border-slate-200/80 hover:border-purple-200 hover:shadow-lg transition-all flex flex-col items-center text-center justify-between group space-y-4"
			>
				<!-- Profile Photo with Elegant Ring -->
				<div class="relative">
					<div class="w-28 h-28 sm:w-32 sm:h-32 rounded-full overflow-hidden ring-4 ring-purple-100 group-hover:ring-[#7458A2]/30 shadow-md transition-all">
						<img
							src={member.photo}
							alt={member.name}
							class="w-full h-full object-cover group-hover:scale-105 transition-transform duration-300"
							loading="lazy"
						/>
					</div>
					<div class="absolute bottom-0 right-1 w-6 h-6 rounded-full bg-emerald-500 text-white flex items-center justify-center shadow-xs">
						<CheckCircle2 class="w-4 h-4" />
					</div>
				</div>

				<!-- Member Credentials -->
				<div class="space-y-1.5 w-full">
					<span class="inline-block px-2.5 py-0.5 rounded-full text-[10px] font-bold uppercase tracking-wider border {member.badgeClass}">
						{member.badge}
					</span>

					<h3 class="text-base font-bold text-[#2D264B] group-hover:text-[#7458A2] transition-colors leading-snug">
						{member.name}
					</h3>

					<p class="text-xs text-slate-500">
						{member.department}
					</p>
					<p class="text-[11px] font-medium text-slate-400">
						{member.institution}
					</p>
				</div>
			</div>
		{/each}
	</div>
</section>
