import { registerRoot, Still } from "remotion";
import { Thumb07, THUMBS07 } from "./Thumb07";

registerRoot(() => <>{THUMBS07.map((t) => <Still key={t.id} id={t.id} component={Thumb07} width={1920} height={1080} defaultProps={t.props} />)}</>);
