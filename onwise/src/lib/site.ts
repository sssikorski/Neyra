import site from '../content/site.json';

export { site };

/** Analytics event names. Keep in sync with Plausible goals. */
export const EVENTS = {
  heroCta: 'Hero CTA',
  pricingView: 'Pricing View',
  demoSent: 'Demo Sent',
  waitlistSent: 'Waitlist Sent',
  signInSent: 'Sign In Sent',
} as const;
