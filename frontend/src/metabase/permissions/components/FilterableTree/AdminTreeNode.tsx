import { forwardRef } from "react";

import { Tree } from "metabase/common/components/tree";
import type { TreeNodeProps } from "metabase/common/components/tree/types";

import { isEmbeddingHubPermissions } from "../../utils/is-embedding-hub";

import styles from "./AdminTreeNode.module.css";

/**
 * Uses the permissions tree styles for the current area. See `is-embedding-hub.ts`.
 */
export const AdminTreeNode = forwardRef<HTMLLIElement, TreeNodeProps>(
  function AdminTreeNode(props, ref) {
    if (isEmbeddingHubPermissions()) {
      const className = props.isSelected
        ? styles.hubSelected
        : styles.hubUnselected;

      return <Tree.Node {...props} ref={ref} className={className} />;
    }

    return (
      <Tree.Node
        {...props}
        ref={ref}
        className={styles.adminItem}
        aria-current={props.isSelected || undefined}
      />
    );
  },
);
