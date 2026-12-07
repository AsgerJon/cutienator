//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick3D/6.12.0/QtQuick3D/private/qquick3dscenerenderer_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQuick3D/private/qtquick3dglobal_p.h>
#include <QtQuick3D/QtQuick3D>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3D/private/qquick3dscenerenderer_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QQuick3DRenderLayerHelpers::updateLayerNodeHelper(const
//      QQuick3DViewport &view3D, const
//      std::shared_ptr<QSSGRenderContextInterface> &rci, QSSGRenderLayer
//      &layerNode, bool &aaIsDirty, bool &temporalIsDirty)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QQuick3DRenderLayerHelpers21updateLayerNodeHelperERK16QQuick3DViewportRKSt10shared_ptrI26QSSGRenderContextInterfaceER15QSSGRenderLayerRbSA_(
    const QQuick3DViewport *view3D,
    const std::shared_ptr<QSSGRenderContextInterface> *rci,
    QSSGRenderLayer *layerNode,
    bool *aaIsDirty,
    bool *temporalIsDirty) {
  QQuick3DRenderLayerHelpers::updateLayerNodeHelper(
      *view3D,
      *rci,
      *layerNode,
      *aaIsDirty,
      *temporalIsDirty);
}

//  QQuick3DRenderLayerHelpers::~QQuick3DRenderLayerHelpers()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QQuick3DRenderLayerHelpersD1Ev(
    QQuick3DRenderLayerHelpers *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQuick3DRenderLayerHelpers::QQuick3DRenderLayerHelpers()
extern "C" Q_DECL_EXPORT
QQuick3DRenderLayerHelpers *ritual_ZN26QQuick3DRenderLayerHelpersC1Ev() {
  return new QQuick3DRenderLayerHelpers();
}

//  QQuick3DRenderLayerHelpers::QQuick3DRenderLayerHelpers(const
//      QQuick3DRenderLayerHelpers &other)
extern "C" Q_DECL_EXPORT
QQuick3DRenderLayerHelpers *ritual_ZN26QQuick3DRenderLayerHelpersC1ERKS_(
    const QQuick3DRenderLayerHelpers *other) {
  return new QQuick3DRenderLayerHelpers(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#include <QtQuick3DRuntimeRender/ssg/qssgrendercontextcore.h>

//  a std::shared_ptr<QSSGRenderContextInterface> Python holds (get)
extern "C" Q_DECL_EXPORT
QSSGRenderContextInterface *ritual_get_QQuick3DRenderLayerHelpers__ssp_QSSGRenderContextInterface(
    std::shared_ptr<QSSGRenderContextInterface> *self) {
  return self->get();
}

//  a std::shared_ptr<QSSGRenderContextInterface> Python holds (share)
extern "C" Q_DECL_EXPORT
std::shared_ptr<QSSGRenderContextInterface> *ritual_share_QQuick3DRenderLayerHelpers__ssp_QSSGRenderContextInterface(
    QSSGRenderContextInterface *self) {
  return new std::shared_ptr<QSSGRenderContextInterface>(self);
}

//  a std::shared_ptr<QSSGRenderContextInterface> Python holds (drop)
extern "C" Q_DECL_EXPORT
void ritual_drop_QQuick3DRenderLayerHelpers__ssp_QSSGRenderContextInterface(
    std::shared_ptr<QSSGRenderContextInterface> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuick3DRenderLayerHelpers, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuick3DRenderLayerHelpers() {
  return new QMetaType(QMetaType::fromType<QQuick3DRenderLayerHelpers>());
}
