import site from '../content/site.json';

export { site };

/** Where "Get Wise Office" buttons lead (the demo form). Waitlist mode opens the waitlist dialog (fallback: /start). */
export function signupHref(): string {
  return site.signup.mode === 'link' && site.signup.url ? site.signup.url : '/start';
}

export const isWaitlist = site.signup.mode !== 'link' || !site.signup.url;

/** Analytics event names. Keep in sync with Plausible goals. */
export const EVENTS = {
  heroCta: 'Hero CTA',
  pricingView: 'Pricing View',
  demoSent: 'Demo Sent',
  waitlistSent: 'Waitlist Sent',
} as const;
