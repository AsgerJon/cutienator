//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qsgbatchrenderer_p.h, Qt 6.12.0. Edited
//  by hand on 2026-11-30: the constructor, with the code its table of
//  virtual functions needs, is added at the end. Kept as it is when the
//  generator runs again.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qsgbatchrenderer_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qmatrix4x4.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qsgbatchrenderer_p.h>
#include <QtCore/qmath.h>
#include <QtCore/QElapsedTimer>
#include <QtCore/QtNumeric>
#include <QtGui/QGuiApplication>
#include <QtCore/private/qnumeric_p.h>
#include <QtQuick/private/qsgmaterialshader_p.h>
#include <QtQuick/private/qsgrhivisualizer_p.h>
#include <QtQuick/private/qsgnode_p.h>
#include <algorithm>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdeclarative/src/quick/scenegraph/coreapi/qsgbatchrenderer.cpp, line 48, as local:qsgbatchrenderer.cpp:SHADOWNODE_TRAVERSE
#define SHADOWNODE_TRAVERSE(NODE) for (Node *child = NODE->firstChild(); child; child = child->sibling())

//  from ../qtdeclarative/src/quick/scenegraph/coreapi/qsgbatchrenderer.cpp, line 76, as local:qsgbatchrenderer.cpp:isTranslate
namespace QSGBatchRenderer {
static bool isTranslate(const QMatrix4x4 &m) { return m.flags() <= QMatrix4x4::Translation; }
}  // namespace QSGBatchRenderer

//  from ../qtdeclarative/src/quick/scenegraph/coreapi/qsgbatchrenderer.cpp, line 80, as local:qsgbatchrenderer.cpp:OPAQUE_LIMIT
namespace QSGBatchRenderer {
const float OPAQUE_LIMIT                = 0.999f;
}  // namespace QSGBatchRenderer

//  from ../qtdeclarative/src/quick/scenegraph/coreapi/qsgbatchrenderer.cpp, line 603, as _ZN16QSGBatchRenderer7Updater20updateRootTransformsEPNS_4NodeES2_RK10QMatrix4x4
namespace QSGBatchRenderer {
inline void Updater::updateRootTransforms(Node *node, Node *root, const QMatrix4x4 &combined)
{
    BatchRootInfo *info = renderer->batchRootInfo(node);
    QMatrix4x4 m;
    Node *n = node;

    while (n != root) {
        if (n->type() == QSGNode::TransformNodeType)
            m = static_cast<QSGTransformNode *>(n->sgNode)->matrix() * m;
        n = n->parent();
    }

    m = combined * m;

    if (node->type() == QSGNode::ClipNodeType) {
        static_cast<ClipBatchRootInfo *>(info)->matrix = m;
    } else {
        Q_ASSERT(node->type() == QSGNode::TransformNodeType);
        static_cast<QSGTransformNode *>(node->sgNode)->setCombinedMatrix(m);
    }

    for (QSet<Node *>::const_iterator it = info->subRoots.constBegin();
         it != info->subRoots.constEnd(); ++it) {
        updateRootTransforms(*it, node, m);
    }
}
}  // namespace QSGBatchRenderer
//  -----------------------------------------------------------------------

//  void QSGBatchRenderer::Updater::updateRootTransforms(Node *n, Node *root,
//      const QMatrix4x4 &combined)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSGBatchRenderer7Updater20updateRootTransformsEPNS_4NodeES2_RK10QMatrix4x4(
    QSGBatchRenderer::Updater *self,
    QSGBatchRenderer::Node *n,
    QSGBatchRenderer::Node *root,
    const QMatrix4x4 *combined) {
  self->updateRootTransforms(n, root, *combined);
}

//  void QSGBatchRenderer::Updater::updateStates(QSGNode *n)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSGBatchRenderer7Updater12updateStatesEP7QSGNode(
    QSGBatchRenderer::Updater *self,
    QSGNode *n) {
  self->updateStates(n);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member Renderer * QSGBatchRenderer::Updater::renderer
extern "C" Q_DECL_EXPORT
QSGBatchRenderer::Renderer *ritual_get_16QSGBatchRenderer7Updater8renderer(
    QSGBatchRenderer::Updater *self) {
  return self->renderer;
}

//  writes the data member Renderer * QSGBatchRenderer::Updater::renderer
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer7Updater8renderer(
    QSGBatchRenderer::Updater *self,
    QSGBatchRenderer::Renderer *value) {
  self->renderer = value;
}

//  reads the data member int QSGBatchRenderer::Updater::m_added
extern "C" Q_DECL_EXPORT
int ritual_get_16QSGBatchRenderer7Updater7m_added(
    QSGBatchRenderer::Updater *self) {
  return self->m_added;
}

//  writes the data member int QSGBatchRenderer::Updater::m_added
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer7Updater7m_added(
    QSGBatchRenderer::Updater *self,
    int value) {
  self->m_added = value;
}

//  reads the data member int QSGBatchRenderer::Updater::m_transformChange
extern "C" Q_DECL_EXPORT
int ritual_get_16QSGBatchRenderer7Updater17m_transformChange(
    QSGBatchRenderer::Updater *self) {
  return self->m_transformChange;
}

//  writes the data member int QSGBatchRenderer::Updater::m_transformChange
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer7Updater17m_transformChange(
    QSGBatchRenderer::Updater *self,
    int value) {
  self->m_transformChange = value;
}

//  reads the data member int QSGBatchRenderer::Updater::m_opacityChange
extern "C" Q_DECL_EXPORT
int ritual_get_16QSGBatchRenderer7Updater15m_opacityChange(
    QSGBatchRenderer::Updater *self) {
  return self->m_opacityChange;
}

//  writes the data member int QSGBatchRenderer::Updater::m_opacityChange
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer7Updater15m_opacityChange(
    QSGBatchRenderer::Updater *self,
    int value) {
  self->m_opacityChange = value;
}

//  reads the data member QMatrix4x4
//      QSGBatchRenderer::Updater::m_identityMatrix
extern "C" Q_DECL_EXPORT
QMatrix4x4 *ritual_get_16QSGBatchRenderer7Updater16m_identityMatrix(
    QSGBatchRenderer::Updater *self) {
  return &self->m_identityMatrix;
}

//  writes the data member QMatrix4x4
//      QSGBatchRenderer::Updater::m_identityMatrix
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer7Updater16m_identityMatrix(
    QSGBatchRenderer::Updater *self,
    const QMatrix4x4 *value) {
  self->m_identityMatrix = *value;
}

//  Added by hand on 2026-11-30: the constructor, and what the table of
//  virtual functions of QSGBatchRenderer::Updater names that this file
//  did not have, with what that calls, taken from qsgbatchrenderer.cpp.
//  Qt's library keeps Updater to itself, so its table is written here,
//  from these copies made 'inline'. The debug switches are read anew
//  here from QSG_RENDERER_DEBUG, as Qt reads them.

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it. Taken by hand.

//  from ../qtdeclarative/src/quick/scenegraph/coreapi/qsgbatchrenderer.cpp, line 32, as local:qsgbatchrenderer.cpp:debug_build
namespace QSGBatchRenderer {
#define DECLARE_DEBUG_VAR(variable) \
    static bool debug_ ## variable() \
    { static bool value = qgetenv("QSG_RENDERER_DEBUG").contains(QT_STRINGIFY(variable)); return value; }
DECLARE_DEBUG_VAR(build)
DECLARE_DEBUG_VAR(roots)
#undef DECLARE_DEBUG_VAR
}  // namespace QSGBatchRenderer

//  from ../qtdeclarative/src/quick/scenegraph/coreapi/qsgbatchrenderer.cpp, line 319, as _ZN16QSGBatchRenderer19qsg_dumpShadowRootsEPNS_13BatchRootInfoEi
namespace QSGBatchRenderer {
inline void qsg_dumpShadowRoots(BatchRootInfo *i, int indent)
{
    static int extraIndent = 0;
    ++extraIndent;

    QByteArray ind(indent + extraIndent + 10, ' ');

    if (!i) {
        qDebug("%s - no info", ind.constData());
    } else {
        qDebug() << ind.constData() << "- parent:" << i->parentRoot << "orders" << i->firstOrder << "->" << i->lastOrder << ", avail:" << i->availableOrders;
        for (QSet<Node *>::const_iterator it = i->subRoots.constBegin();
             it != i->subRoots.constEnd(); ++it) {
            qDebug() << ind.constData() << "-" << *it;
            qsg_dumpShadowRoots((*it)->rootInfo(), indent);
        }
    }

    --extraIndent;
}
}  // namespace QSGBatchRenderer

//  from ../qtdeclarative/src/quick/scenegraph/coreapi/qsgbatchrenderer.cpp, line 340, as _ZN16QSGBatchRenderer19qsg_dumpShadowRootsEPNS_4NodeE
namespace QSGBatchRenderer {
inline void qsg_dumpShadowRoots(Node *n)
{
#ifndef QT_NO_DEBUG_OUTPUT
    static int indent = 0;
    ++indent;

    QByteArray ind(indent, ' ');

    if (n->type() == QSGNode::ClipNodeType || n->isBatchRoot) {
        qDebug() << ind.constData() << "[X]" << n->sgNode << Qt::hex << uint(n->sgNode->flags());
        qsg_dumpShadowRoots(n->rootInfo(), indent);
    } else {
        QDebug d = qDebug();
        d << ind.constData() << "[ ]" << n->sgNode << Qt::hex << uint(n->sgNode->flags());
        if (n->type() == QSGNode::GeometryNodeType)
            d << "order" << Qt::dec << n->element()->order;
    }

    SHADOWNODE_TRAVERSE(n)
            qsg_dumpShadowRoots(child);

    --indent;
#else
    Q_UNUSED(n);
#endif
}
}  // namespace QSGBatchRenderer

//  from ../qtdeclarative/src/quick/scenegraph/coreapi/qsgbatchrenderer.cpp, line 367, as _ZN16QSGBatchRenderer7UpdaterC1EPNS_8RendererE
namespace QSGBatchRenderer {
inline Updater::Updater(Renderer *r)
    : renderer(r)
    , m_roots(32)
    , m_rootMatrices(8)
{
    m_roots.add(0);
    m_combined_matrix_stack.add(&m_identityMatrix);
    m_rootMatrices.add(m_identityMatrix);
}
}  // namespace QSGBatchRenderer

//  from ../qtdeclarative/src/quick/scenegraph/coreapi/qsgbatchrenderer.cpp, line 377, as _ZN16QSGBatchRenderer7Updater12updateStatesEP7QSGNode
namespace QSGBatchRenderer {
inline void Updater::updateStates(QSGNode *n)
{
    m_current_clip = nullptr;

    m_added = 0;
    m_transformChange = 0;
    m_opacityChange = 0;

    Node *sn = renderer->m_nodes.value(n, 0);
    Q_ASSERT(sn);

    if (Q_UNLIKELY(debug_roots()))
        qsg_dumpShadowRoots(sn);

    if (Q_UNLIKELY(debug_build())) {
        qDebug("Updater::updateStates()");
        if (sn->dirtyState & (QSGNode::DirtyNodeAdded << 16))
            qDebug(" - nodes have been added");
        if (sn->dirtyState & (QSGNode::DirtyMatrix << 16))
            qDebug(" - transforms have changed");
        if (sn->dirtyState & (QSGNode::DirtyOpacity << 16))
            qDebug(" - opacity has changed");
        if (uint(sn->dirtyState) & uint(QSGNode::DirtyForceUpdate << 16))
            qDebug(" - forceupdate");
    }

    if (Q_UNLIKELY(renderer->m_visualizer->mode() == Visualizer::VisualizeChanges))
        renderer->m_visualizer->visualizeChangesPrepare(sn);

    visitNode(sn);
}
}  // namespace QSGBatchRenderer

//  from ../qtdeclarative/src/quick/scenegraph/coreapi/qsgbatchrenderer.cpp, line 409, as _ZN16QSGBatchRenderer7Updater9visitNodeEPNS_4NodeE
namespace QSGBatchRenderer {
inline void Updater::visitNode(Node *n)
{
    if (m_added == 0 && n->dirtyState == 0 && m_force_update == 0 && m_transformChange == 0 && m_opacityChange == 0)
        return;

    int count = m_added;
    if (n->dirtyState & QSGNode::DirtyNodeAdded)
        ++m_added;

    int force = m_force_update;
    if (n->dirtyState & QSGNode::DirtyForceUpdate)
        ++m_force_update;

    switch (n->type()) {
    case QSGNode::OpacityNodeType:
        visitOpacityNode(n);
        break;
    case QSGNode::TransformNodeType:
        visitTransformNode(n);
        break;
    case QSGNode::GeometryNodeType:
        visitGeometryNode(n);
        break;
    case QSGNode::ClipNodeType:
        visitClipNode(n);
        break;
    case QSGNode::RenderNodeType:
        if (m_added)
            n->renderNodeElement()->root = m_roots.last();
        Q_FALLTHROUGH();    // to visit children
    default:
        SHADOWNODE_TRAVERSE(n) visitNode(child);
        break;
    }

    m_added = count;
    m_force_update = force;
    n->dirtyState = {};
}
}  // namespace QSGBatchRenderer

//  from ../qtdeclarative/src/quick/scenegraph/coreapi/qsgbatchrenderer.cpp, line 449, as _ZN16QSGBatchRenderer7Updater13visitClipNodeEPNS_4NodeE
namespace QSGBatchRenderer {
inline void Updater::visitClipNode(Node *n)
{
    ClipBatchRootInfo *extra = n->clipInfo();

    QSGClipNode *cn = static_cast<QSGClipNode *>(n->sgNode);

    if (m_roots.last() && m_added > 0)
        renderer->registerBatchRoot(n, m_roots.last());

    cn->setRendererClipList(m_current_clip);
    m_current_clip = cn;
    m_roots << n;
    m_rootMatrices.add(m_rootMatrices.last() * *m_combined_matrix_stack.last());
    extra->matrix = m_rootMatrices.last();
    cn->setRendererMatrix(&extra->matrix);
    m_combined_matrix_stack << &m_identityMatrix;

    SHADOWNODE_TRAVERSE(n) visitNode(child);

    m_current_clip = cn->clipList();
    m_rootMatrices.pop_back();
    m_combined_matrix_stack.pop_back();
    m_roots.pop_back();
}
}  // namespace QSGBatchRenderer

//  from ../qtdeclarative/src/quick/scenegraph/coreapi/qsgbatchrenderer.cpp, line 474, as _ZN16QSGBatchRenderer7Updater16visitOpacityNodeEPNS_4NodeE
namespace QSGBatchRenderer {
inline void Updater::visitOpacityNode(Node *n)
{
    QSGOpacityNode *on = static_cast<QSGOpacityNode *>(n->sgNode);

    qreal combined = m_opacity_stack.last() * on->opacity();
    on->setCombinedOpacity(combined);
    m_opacity_stack.add(combined);

    if (m_added == 0 && n->dirtyState & QSGNode::DirtyOpacity) {
        bool was = n->isOpaque;
        bool is = on->opacity() > OPAQUE_LIMIT;
        if (was != is) {
            renderer->m_rebuild = Renderer::FullRebuild;
            n->isOpaque = is;
        }
        ++m_opacityChange;
        SHADOWNODE_TRAVERSE(n) visitNode(child);
        --m_opacityChange;
    } else {
        if (m_added > 0)
            n->isOpaque = on->opacity() > OPAQUE_LIMIT;
        SHADOWNODE_TRAVERSE(n) visitNode(child);
    }

    m_opacity_stack.pop_back();
}
}  // namespace QSGBatchRenderer

//  from ../qtdeclarative/src/quick/scenegraph/coreapi/qsgbatchrenderer.cpp, line 501, as _ZN16QSGBatchRenderer7Updater18visitTransformNodeEPNS_4NodeE
namespace QSGBatchRenderer {
inline void Updater::visitTransformNode(Node *n)
{
    bool popMatrixStack = false;
    bool popRootStack = false;
    bool dirty = n->dirtyState & QSGNode::DirtyMatrix;

    QSGTransformNode *tn = static_cast<QSGTransformNode *>(n->sgNode);

    if (n->isBatchRoot) {
        if (m_added > 0 && m_roots.last())
            renderer->registerBatchRoot(n, m_roots.last());
        tn->setCombinedMatrix(m_rootMatrices.last() * *m_combined_matrix_stack.last() * tn->matrix());

        // The only change in this subtree is ourselves and we are a batch root, so
        // only update subroots and return, saving tons of child-processing (flickable-panning)

        if (!n->becameBatchRoot && m_added == 0 && m_force_update == 0 && m_opacityChange == 0 && dirty && (n->dirtyState & ~QSGNode::DirtyMatrix) == 0) {
            BatchRootInfo *info = renderer->batchRootInfo(n);
            for (QSet<Node *>::const_iterator it = info->subRoots.constBegin();
                 it != info->subRoots.constEnd(); ++it) {
                updateRootTransforms(*it, n, tn->combinedMatrix());
            }
            return;
        }

        n->becameBatchRoot = false;

        m_combined_matrix_stack.add(&m_identityMatrix);
        m_roots.add(n);
        m_rootMatrices.add(tn->combinedMatrix());

        popMatrixStack = true;
        popRootStack = true;
    } else if (!tn->matrix().isIdentity()) {
        tn->setCombinedMatrix(*m_combined_matrix_stack.last() * tn->matrix());
        m_combined_matrix_stack.add(&tn->combinedMatrix());
        popMatrixStack = true;
    } else {
        tn->setCombinedMatrix(*m_combined_matrix_stack.last());
    }

    if (dirty)
        ++m_transformChange;

    SHADOWNODE_TRAVERSE(n) visitNode(child);

    if (dirty)
        --m_transformChange;
    if (popMatrixStack)
        m_combined_matrix_stack.pop_back();
    if (popRootStack) {
        m_roots.pop_back();
        m_rootMatrices.pop_back();
    }
}
}  // namespace QSGBatchRenderer

//  from ../qtdeclarative/src/quick/scenegraph/coreapi/qsgbatchrenderer.cpp, line 557, as _ZN16QSGBatchRenderer7Updater17visitGeometryNodeEPNS_4NodeE
namespace QSGBatchRenderer {
inline void Updater::visitGeometryNode(Node *n)
{
    QSGGeometryNode *gn = static_cast<QSGGeometryNode *>(n->sgNode);

    gn->setRendererMatrix(m_combined_matrix_stack.last());
    gn->setRendererClipList(m_current_clip);
    gn->setInheritedOpacity(m_opacity_stack.last());

    if (m_added) {
        Element *e = n->element();
        e->root = m_roots.last();
        e->translateOnlyToRoot = isTranslate(*gn->matrix());

        if (e->root) {
            BatchRootInfo *info = renderer->batchRootInfo(e->root);
            while (info != nullptr) {
                info->availableOrders--;
                if (info->availableOrders < 0) {
                    renderer->m_rebuild |= Renderer::BuildRenderLists;
                } else {
                    renderer->m_rebuild |= Renderer::BuildRenderListsForTaggedRoots;
                    renderer->m_taggedRoots << e->root;
                }
                if (info->parentRoot != nullptr)
                    info = renderer->batchRootInfo(info->parentRoot);
                else
                    info = nullptr;
            }
        } else {
            renderer->m_rebuild |= Renderer::FullRebuild;
        }
    } else {
        if (m_transformChange) {
            Element *e = n->element();
            e->translateOnlyToRoot = isTranslate(*gn->matrix());
        }
        if (m_opacityChange) {
            Element *e = n->element();
            if (e->batch)
                renderer->invalidateBatchAndOverlappingRenderOrders(e->batch);
        }
    }

    SHADOWNODE_TRAVERSE(n) visitNode(child);
}
}  // namespace QSGBatchRenderer

//  -----------------------------------------------------------------------

//  QSGBatchRenderer::Updater::Updater(Renderer *r)
extern "C" Q_DECL_EXPORT
QSGBatchRenderer::Updater *ritual_ZN16QSGBatchRenderer7UpdaterC1EPNS_8RendererE(
    QSGBatchRenderer::Renderer *r) {
  return new QSGBatchRenderer::Updater(r);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  void QSGBatchRenderer::Updater::visitOpacityNode(Node *n)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSGBatchRenderer7Updater16visitOpacityNodeEPNS_4NodeE(
    QSGBatchRenderer::Updater *self,
    QSGBatchRenderer::Node *n) {
  self->visitOpacityNode(n);
}

//  void QSGBatchRenderer::Updater::visitTransformNode(Node *n)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSGBatchRenderer7Updater18visitTransformNodeEPNS_4NodeE(
    QSGBatchRenderer::Updater *self,
    QSGBatchRenderer::Node *n) {
  self->visitTransformNode(n);
}

//  void QSGBatchRenderer::Updater::visitGeometryNode(Node *n)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSGBatchRenderer7Updater17visitGeometryNodeEPNS_4NodeE(
    QSGBatchRenderer::Updater *self,
    QSGBatchRenderer::Node *n) {
  self->visitGeometryNode(n);
}

//  void QSGBatchRenderer::Updater::visitClipNode(Node *n)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSGBatchRenderer7Updater13visitClipNodeEPNS_4NodeE(
    QSGBatchRenderer::Updater *self,
    QSGBatchRenderer::Node *n) {
  self->visitClipNode(n);
}

//  void QSGBatchRenderer::Updater::visitNode(Node *n)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSGBatchRenderer7Updater9visitNodeEPNS_4NodeE(
    QSGBatchRenderer::Updater *self,
    QSGBatchRenderer::Node *n) {
  self->visitNode(n);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSGBatchRenderer::Updater, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSGBatchRenderer_Updater() {
  return new QMetaType(QMetaType::fromType<QSGBatchRenderer::Updater>());
}
