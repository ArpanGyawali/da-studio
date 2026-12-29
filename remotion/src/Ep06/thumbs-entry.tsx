import { registerRoot, Still } from "remotion";
import { Thumb06, THUMBS06 } from "./Thumb06";

registerRoot(() => <>{THUMBS06.map((t) => <Still key={t.id} id={t.id} component={Thumb06} width={1920} height={1080} defaultProps={t.props} />)}</>);