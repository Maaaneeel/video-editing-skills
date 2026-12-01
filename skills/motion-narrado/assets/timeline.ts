/** Use segundos no arquivo de direção. Quantize apenas na composição de saída. */
export type Cue = {at: number; value: number; easing?: "linear" | "out" | "smooth"};

/** Intervalos semiabertos. Antes do primeiro e após o último, sustenta a pose. */
export function sampleCues(seconds: number, cues: readonly Cue[]): number {
  if (!cues.length) throw new Error("Inclua pelo menos uma pose.");
  if (seconds <= cues[0].at) return cues[0].value;
  for (let index = 1; index < cues.length; index++) {
    const from = cues[index - 1], to = cues[index];
    if (to.at <= from.at) throw new Error("As poses precisam de tempos crescentes.");
    if (seconds <= to.at) {
      const p = (seconds - from.at) / (to.at - from.at);
      const t = to.easing === "out" ? 1 - (1 - p) ** 3 :
                to.easing === "smooth" ? p * p * (3 - 2 * p) : p;
      return from.value + (to.value - from.value) * t;
    }
  }
  return cues[cues.length - 1].value;
}

/** Seleciona a cena ativa, inclusive ao saltar diretamente até um quadro. */
export function shotAt(seconds: number, starts: readonly number[]): number {
  if (!starts.length) throw new Error("Timeline vazia.");
  const next = starts.findIndex(start => start > seconds);
  return Math.max(0, next < 0 ? starts.length - 1 : next - 1);
}
