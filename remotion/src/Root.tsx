import React from "react";
import { Composition } from "remotion";
import { OceanRangerShort, OCEAN_RANGER_FRAMES } from "./videos/ocean-ranger/Bridge";

export const RemotionRoot: React.FC = () => (
  <>
    <Composition id="OceanRangerShort" component={OceanRangerShort} durationInFrames={OCEAN_RANGER_FRAMES} fps={30} width={1080} height={1920} />
  </>
);
