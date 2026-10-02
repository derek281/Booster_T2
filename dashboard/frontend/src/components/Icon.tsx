/**
 * Icon registry. Components refer to icons by semantic name so the icon set
 * can be swapped in one place. Glyphs come from lucide-react (ISC licence).
 */
import {
  Activity,
  ArrowRight,
  BicepsFlexed,
  Bot,
  BrainCircuit,
  Cog,
  Cpu,
  FileText,
  Footprints,
  Gamepad2,
  Grab,
  Grip,
  Hand,
  House,
  Keyboard,
  Layers,
  MapPin,
  Mic,
  Navigation,
  OctagonAlert,
  PanelLeftClose,
  PanelLeftOpen,
  PersonStanding,
  Play,
  Radar,
  ScanEye,
  ScanFace,
  Server,
  Settings,
  Shield,
  SlidersHorizontal,
  Table2,
  Timer,
  TriangleAlert,
  Video,
  VideoOff,
  Wifi,
  Wrench,
  Zap,
  type LucideIcon,
} from "lucide-react";

const ICONS = {
  // navigation
  overview: House,
  teleop: Gamepad2,
  motions: PersonStanding,
  sensors: Radar,
  safety: Shield,
  perception: ScanEye,
  navigation: Navigation,
  manipulation: Wrench,
  ai: BrainCircuit,
  replay: Play,
  logs: FileText,
  settings: Settings,
  // subsystems
  robot: Bot,
  ros: Grip,
  backend: Server,
  network: Wifi,
  camera: Video,
  sdk: Cpu,
  state: Layers,
  mode: SlidersHorizontal,
  execution: Zap,
  uptime: Timer,
  telemetry: Activity,
  // capabilities
  locomotion: Footprints,
  posture: PersonStanding,
  builtin_action: Cog,
  head: ScanFace,
  arms: BicepsFlexed,
  gripper: Grab,
  dexterous_hand: Hand,
  map_pin: MapPin,
  voice: Mic,
  // ui
  warning: TriangleAlert,
  error: OctagonAlert,
  collapse: PanelLeftClose,
  expand: PanelLeftOpen,
  arrow_right: ArrowRight,
  table: Table2,
  keyboard: Keyboard,
  camera_off: VideoOff,
} satisfies Record<string, LucideIcon>;

export type IconName = keyof typeof ICONS;

export function Icon({ name, size = 18, strokeWidth = 1.8 }: { name: IconName; size?: number; strokeWidth?: number }) {
  const Glyph = ICONS[name];
  return <Glyph size={size} strokeWidth={strokeWidth} aria-hidden />;
}
