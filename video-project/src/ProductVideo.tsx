import {
  AbsoluteFill,
  interpolate,
  useCurrentFrame,
  Audio,
  Sequence,
  staticFile,
} from "remotion";

// 产品图片列表
const productImages = [
  "product1.jpg",
  "product2.jpg",
  "product3.jpg",
];

// 视频总时长：10秒（30fps * 10 = 300帧）
const TOTAL_FRAMES = 300;
const FPS = 30;

export const ProductVideo: React.FC = () => {
  const frame = useCurrentFrame();

  // LOGO淡入动画 (0-2秒 = 0-60帧)
  const logoOpacity = interpolate(frame, [0, 30, 60], [0, 1, 1], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });

  const logoScale = interpolate(frame, [0, 30], [0.8, 1], {
    extrapolateRight: "clamp",
  });

  // 产品图片轮播时间点
  const image1Opacity = interpolate(frame, [60, 90, 180], [0, 1, 1], {
    extrapolateRight: "clamp",
  });

  const image2Opacity = interpolate(frame, [90, 120, 210], [0, 1, 1], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });

  const image3Opacity = interpolate(frame, [120, 150, 240], [0, 1, 1], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });

  const image1Scale = interpolate(frame, [60, 90], [1.1, 1], {
    extrapolateRight: "clamp",
  });

  const image2Scale = interpolate(frame, [90, 120], [1.1, 1], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });

  const image3Scale = interpolate(frame, [120, 150], [1.1, 1], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });

  // 文字淡入
  const textOpacity = interpolate(frame, [60, 90], [0, 1], {
    extrapolateRight: "clamp",
  });

  const textY = interpolate(frame, [60, 90], [50, 0], {
    extrapolateRight: "clamp",
  });

  return (
    <AbsoluteFill style={{ backgroundColor: "#1a1a2e" }}>
      {/* 背景音乐 */}
      <Audio
        src={staticFile("background-music.mp3")}
        startTimeInVideo={0}
      />

      {/* LOGO淡入动画 (0-3秒) */}
      <Sequence from={0} durationInFrames={90}>
        <AbsoluteFill
          style={{
            display: "flex",
            alignItems: "center",
            justifyContent: "center",
            opacity: logoOpacity,
          }}
        >
          <div
            style={{
              fontSize: 150,
              fontWeight: "bold",
              color: "#ff6b9d",
              textAlign: "center",
              transform: `scale(${logoScale})`,
              textShadow: "0 0 50px rgba(255, 107, 157, 0.5)",
            }}
          >
            🚀
          </div>
          <div
            style={{
              fontSize: 80,
              fontWeight: "bold",
              color: "#ffffff",
              textAlign: "center",
              marginTop: 30,
              transform: `scale(${logoScale})`,
              textShadow: "0 0 30px rgba(255, 255, 255, 0.3)",
            }}
          >
            YOUR BRAND
          </div>
        </AbsoluteFill>
      </Sequence>

      {/* 产品图片轮播 (2-10秒) */}
      <Sequence from={60} durationInFrames={240}>
        {/* 产品图1 (2-6秒) */}
        <AbsoluteFill
          style={{
            display: "flex",
            alignItems: "center",
            justifyContent: "center",
            opacity: image1Opacity,
          }}
        >
          <div
            style={{
              width: 800,
              height: 600,
              backgroundColor: "#16213e",
              borderRadius: 20,
              display: "flex",
              alignItems: "center",
              justifyContent: "center",
              transform: `scale(${image1Scale})`,
              boxShadow: "0 20px 60px rgba(0, 0, 0, 0.5)",
              border: "3px solid #ff6b9d",
            }}
          >
            <div
              style={{
                fontSize: 100,
                color: "#ff6b9d",
              }}
            >
              📱
            </div>
          </div>
        </AbsoluteFill>

        {/* 产品图2 (3-7秒) */}
        <AbsoluteFill
          style={{
            display: "flex",
            alignItems: "center",
            justifyContent: "center",
            opacity: image2Opacity,
          }}
        >
          <div
            style={{
              width: 800,
              height: 600,
              backgroundColor: "#16213e",
              borderRadius: 20,
              display: "flex",
              alignItems: "center",
              justifyContent: "center",
              transform: `scale(${image2Scale})`,
              boxShadow: "0 20px 60px rgba(0, 0, 0, 0.5)",
              border: "3px solid #ff6b9d",
            }}
          >
            <div
              style={{
                fontSize: 100,
                color: "#ff9a9e",
              }}
            >
              💻
            </div>
          </div>
        </AbsoluteFill>

        {/* 产品图3 (4-8秒) */}
        <AbsoluteFill
          style={{
            display: "flex",
            alignItems: "center",
            justifyContent: "center",
            opacity: image3Opacity,
          }}
        >
          <div
            style={{
              width: 800,
              height: 600,
              backgroundColor: "#16213e",
              borderRadius: 20,
              display: "flex",
              alignItems: "center",
              justifyContent: "center",
              transform: `scale(${image3Scale})`,
              boxShadow: "0 20px 60px rgba(0, 0, 0, 0.5)",
            border: "3px solid #ff6b9d",
            }}
          >
            <div
              style={{
                fontSize: 100,
                color: "#ffb6c1",
              }}
            >
              🎮
            </div>
          </div>
        </AbsoluteFill>
      </Sequence>

      {/* 产品介绍文字 (2-10秒) */}
      <Sequence from={60} durationInFrames={240}>
        <AbsoluteFill
          style={{
            display: "flex",
            alignItems: "center",
            justifyContent: "center",
          }}
        >
          <div
            style={{
              marginTop: 350,
              opacity: textOpacity,
              transform: `translateY(${textY}px)`,
              textAlign: "center",
            }}
          >
            <h2
              style={{
                fontSize: 60,
                fontWeight: "bold",
                color: "#ffffff",
                margin: "0 0 20px 0",
                textShadow: "0 0 20px rgba(255, 255, 255, 0.5)",
              }}
            >
              精选产品展示
            </h2>
            <p
              style={{
                fontSize: 30,
                color: "#b8c1ec",
                margin: 0,
              }}
            >
              优质品质 · 创新设计 · 极致体验
            </p>
          </div>
        </AbsoluteFill>
      </Sequence>

      {/* 页脚信息 (6-10秒) */}
      <Sequence from={180} durationInFrames={120}>
        <AbsoluteFill
          style={{
            display: "flex",
            alignItems: "flex-end",
            justifyContent: "center",
          }}
        >
          <div
            style={{
              marginBottom: 50,
              textAlign: "center",
              fontSize: 24,
              color: "#ffffff",
              opacity: 0.8,
            }}
          >
            www.yourbrand.com | 联系我们
          </div>
        </AbsoluteFill>
      </Sequence>
    </AbsoluteFill>
  );
};
