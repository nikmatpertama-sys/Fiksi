import React from "react";
import { Composition, registerRoot } from "remotion";
import { BridgeShort, BRIDGE_FRAMES } from "../../videos/anton_char/Bridge";
import { AntonSheets } from "../../videos/anton_char/Sheets";
const Root: React.FC = () => (<>
  <Composition id="AntonShort" component={BridgeShort} durationInFrames={BRIDGE_FRAMES} fps={30} width={1080} height={1920} />
  <Composition id="AntonSheets" component={AntonSheets} durationInFrames={10} fps={30} width={1600} height={1000} />
</>);
registerRoot(Root);
