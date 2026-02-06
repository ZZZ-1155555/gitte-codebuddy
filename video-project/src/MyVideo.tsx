import { AbsoluteFill, interpolate, useCurrentFrame, Video } from "remotion";

export const MyVideo: React.FC = () => {
  const frame = useCurrentFrame();
  const opacity = interpolate(frame, [0, 30], [0, 1], {
    extrapolateRight: "clamp",
  });

  return (
    <AbsoluteFill style={{ backgroundColor: "#f0f0f0" }}>
      <div
        style={{
          opacity,
          fontSize: 120,
          fontWeight: "bold",
          color: "#ff6b9d",
          display: "flex",
          alignItems: "center",
          justifyContent: "center",
          height: "100%",
        }}
      >
        🎬 Hello Remotion! 🎬
      </div>
    </AbsoluteFill>
  );
};
