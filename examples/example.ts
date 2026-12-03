// TypeScript
interface Entry { name: string; version: number }
export function label(entry: Entry): string {
  return `${entry.name} v${entry.version}`;
}
