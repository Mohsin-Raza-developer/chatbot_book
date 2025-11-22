/**
 * Docusaurus Root Component
 *
 * This component wraps the entire site with the AnalyticsTracker,
 * and includes the FloatingChatBot component,
 * enabling automatic tracking of user interactions (page views, scroll depth, etc.)
 *
 * GA4 is configured via the GA4_MEASUREMENT_ID environment variable.
 * If not set, analytics will not load.
 */

import React from 'react';
import { AnalyticsTracker } from '@/components/AnalyticsTracker';
import FloatingChatBot from '@/components/ChatBot/FloatingChatBot';

export default function Root({ children }: { children: React.ReactNode }) {
  return (
    <AnalyticsTracker>
      {children}
      <FloatingChatBot />
    </AnalyticsTracker>
  );
}