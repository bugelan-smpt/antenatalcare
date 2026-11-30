import { jsPDF } from 'jspdf';

export async function downloadModulePdf(
	moduleId: number,
	moduleTitle: string,
	slides: string[],
	onProgress?: (current: number, total: number) => void
): Promise<void> {
	if (slides.length === 0) return;

	// Landscape 16:9 PDF (standard 1280 x 720)
	const pdf = new jsPDF({
		orientation: 'landscape',
		unit: 'px',
		format: [1280, 720]
	});

	for (let i = 0; i < slides.length; i++) {
		if (onProgress) onProgress(i + 1, slides.length);

		if (i > 0) {
			pdf.addPage([1280, 720], 'landscape');
		}

		try {
			const imgData = await loadImageData(slides[i]);
			pdf.addImage(imgData, 'JPEG', 0, 0, 1280, 720, undefined, 'FAST');
		} catch (err) {
			console.error(`Failed to load slide image ${slides[i]}:`, err);
		}
	}

	const safeTitle = moduleTitle.replace(/[^a-zA-Z0-9]/g, '_');
	pdf.save(`Modul_${moduleId}_${safeTitle}.pdf`);
}

function loadImageData(url: string): Promise<string> {
	return new Promise((resolve, reject) => {
		const img = new Image();
		img.crossOrigin = 'anonymous';
		img.onload = () => {
			const canvas = document.createElement('canvas');
			canvas.width = 1280;
			canvas.height = 720;
			const ctx = canvas.getContext('2d');
			if (!ctx) {
				reject(new Error('Canvas context not available'));
				return;
			}
			ctx.drawImage(img, 0, 0, 1280, 720);
			resolve(canvas.toDataURL('image/jpeg', 0.85));
		};
		img.onerror = (e) => reject(e);
		img.src = url;
	});
}
