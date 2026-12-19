// Screens from the OnWise Light prototype. Each has a real screenshot at public/screens/<id>.webp.
// Ids with an HTML fallback in src/components/screens/ still render if the image is removed.
export type ScreenId =
  | 'chats' | 'office' | 'promises' | 'deal' | 'network' | 'gpt' | 'decisions'
  | 'discover' | 'companies' | 'ceo';
