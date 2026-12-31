type OrderedNote = { id: string; data: { pubDate: Date; title: string } };

export function compareNotes(a: OrderedNote, b: OrderedNote) {
  return b.data.pubDate.valueOf() - a.data.pubDate.valueOf()
    || a.data.title.localeCompare(b.data.title)
    || a.id.localeCompare(b.id);
}

export function noteHref(id: string) {
  return `/notes/${id.replace(/\.md$/, "")}`;
}
