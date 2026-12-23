//  Written by hand on 2026-12-22, whole, and kept by hand (the ledger's
//  P213): QSSGDebugDrawSystem, which draws lines, boxes and points into a 3D
//  scene, and the function of QSSGRenderContextInterface that gives it. Qt
//  declares it in a private header of QtQuick3DRuntimeRender. Left out are
//  'prepareGeometry' and 'recordRenderDebugObjects', by which Qt draws them.
#include <QtQuick3DRuntimeRender/ssg/qssgrendercontextcore.h>
#include <QtQuick3DRuntimeRender/private/qssgdebugdrawsystem_p.h>
#include <QtGui/qcolor.h>
#include <QtGui/qvectornd.h>

//  const std::unique_ptr<QSSGDebugDrawSystem>
//      &QSSGRenderContextInterface::debugDrawSystem() const
extern "C" Q_DECL_EXPORT
QSSGDebugDrawSystem *ritual_cute_render_context_debug_draw_system(
    const QSSGRenderContextInterface *self) {
  return self->debugDrawSystem().get();
}

//  bool QSSGDebugDrawSystem::hasContent() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_debug_draw_has_content(const QSSGDebugDrawSystem *self) {
  return self->hasContent();
}

//  void QSSGDebugDrawSystem::drawLine(const QVector3D &startPoint, const
//      QVector3D &endPoint, const QColor &color, bool isPersistent)
extern "C" Q_DECL_EXPORT
void ritual_cute_debug_draw_line(
    QSSGDebugDrawSystem *self, const QVector3D *start, const QVector3D
    *end, const QColor *color, bool persistent) {
  self->drawLine(*start, *end, *color, persistent);
}

//  void QSSGDebugDrawSystem::drawBounds(const QSSGBounds3 &bounds, const
//      QColor &color, bool isPersistent)
extern "C" Q_DECL_EXPORT
void ritual_cute_debug_draw_bounds(
    QSSGDebugDrawSystem *self, const QSSGBounds3 *bounds, const QColor
    *color, bool persistent) {
  self->drawBounds(*bounds, *color, persistent);
}

//  void QSSGDebugDrawSystem::drawPoint(const QVector3D &vertex, const QColor
//      &color, bool isPersistent)
extern "C" Q_DECL_EXPORT
void ritual_cute_debug_draw_point(
    QSSGDebugDrawSystem *self, const QVector3D *vertex, const QColor
    *color, bool persistent) {
  self->drawPoint(*vertex, *color, persistent);
}

//  void QSSGDebugDrawSystem::setEnabled(bool v)
extern "C" Q_DECL_EXPORT
void ritual_cute_debug_draw_set_enabled(QSSGDebugDrawSystem *self, bool on) {
  self->setEnabled(on);
}

//  bool QSSGDebugDrawSystem::isEnabled() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_debug_draw_is_enabled(const QSSGDebugDrawSystem *self) {
  return self->isEnabled();
}
