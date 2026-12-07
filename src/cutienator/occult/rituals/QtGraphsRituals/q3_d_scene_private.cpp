//  Written by dev_tooling.RitualGenerator from the records of
//  QtGraphs/6.12.0/QtGraphs/private/q3dscene_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtGraphs/qgraphsglobal.h>
#include <QtGraphs/private/qgraphsglobal_p.h>
#if (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d)))
#include <QtGraphs/private/qgraphsglobal_p.h>
#if (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d)))
#include <QtGraphs/QtGraphs>
#include <QtGraphs/q3dscene.h>
#endif
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGraphs/private/q3dscene_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qrect.h>
#include <QtCore/qsize.h>
#include <cstring>

//  A Q3DScenePrivate that Python can take functions over in. Every Q3DScenePrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQ3DScenePrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQ3DScenePrivate : public Q3DScenePrivate {
public:
  using Q3DScenePrivate::Q3DScenePrivate;
  void *taken[1] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_DEBUG_STREAM)
    if (!std::strcmp(key, "_ZNK14QObjectPrivate18writeToDebugStreamER6QDebug")) {
      taken[0] = call;
      return true;
    }
#endif  // !defined(QT_NO_DEBUG_STREAM)
    return false;
  }

#if !defined(QT_NO_DEBUG_STREAM)
  //  void QObjectPrivate::writeToDebugStream(QDebug &a0) const
  void writeToDebugStream(QDebug &a0) const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQ3DScenePrivateCall0 cuteCall = reinterpret_cast<CuteQ3DScenePrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  Q3DScene *Q3DScenePrivate::q_func()
extern "C" Q_DECL_EXPORT
Q3DScene *ritual_ZN15Q3DScenePrivate6q_funcEv(Q3DScenePrivate *self) {
  return self->q_func();
}

//  const Q3DScene *Q3DScenePrivate::q_func() const
extern "C" Q_DECL_EXPORT
const Q3DScene *ritual_ZNK15Q3DScenePrivate6q_funcEv(
    const Q3DScenePrivate *self) {
  return self->q_func();
}

//  Q3DScenePrivate::Q3DScenePrivate()
extern "C" Q_DECL_EXPORT
Q3DScenePrivate *ritual_ZN15Q3DScenePrivateC1Ev() {
  return new CuteQ3DScenePrivate();
}

//  Q3DScenePrivate::~Q3DScenePrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN15Q3DScenePrivateD1Ev(Q3DScenePrivate *self) {
  delete self;
}

//  void Q3DScenePrivate::sync(Q3DScenePrivate &other)
extern "C" Q_DECL_EXPORT
void ritual_ZN15Q3DScenePrivate4syncERS_(
    Q3DScenePrivate *self,
    Q3DScenePrivate *other) {
  self->sync(*other);
}

//  void Q3DScenePrivate::setViewport(const QRect viewport)
extern "C" Q_DECL_EXPORT
void ritual_ZN15Q3DScenePrivate11setViewportE5QRect(
    Q3DScenePrivate *self,
    const QRect *viewport) {
  self->setViewport(*viewport);
}

//  void Q3DScenePrivate::setViewportSize(int width, int height)
extern "C" Q_DECL_EXPORT
void ritual_ZN15Q3DScenePrivate15setViewportSizeEii(
    Q3DScenePrivate *self,
    int width,
    int height) {
  self->setViewportSize(width, height);
}

//  void Q3DScenePrivate::setWindowSize(QSize size)
extern "C" Q_DECL_EXPORT
void ritual_ZN15Q3DScenePrivate13setWindowSizeE5QSize(
    Q3DScenePrivate *self,
    const QSize *size) {
  self->setWindowSize(*size);
}

//  QSize Q3DScenePrivate::windowSize() const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK15Q3DScenePrivate10windowSizeEv(
    const Q3DScenePrivate *self) {
  return new QSize(self->windowSize());
}

//  void Q3DScenePrivate::updateDefaultViewports()
extern "C" Q_DECL_EXPORT
void ritual_ZN15Q3DScenePrivate22updateDefaultViewportsEv(
    Q3DScenePrivate *self) {
  self->updateDefaultViewports();
}

//  void Q3DScenePrivate::markDirty()
extern "C" Q_DECL_EXPORT
void ritual_ZN15Q3DScenePrivate9markDirtyEv(Q3DScenePrivate *self) {
  self->markDirty();
}

//  bool Q3DScenePrivate::isInArea(const QRect area, int x, int y) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15Q3DScenePrivate8isInAreaE5QRectii(
    const Q3DScenePrivate *self,
    const QRect *area,
    int x,
    int y) {
  return self->isInArea(*area, x, y);
}

#endif  // (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d)))

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d)))
#include <QtCore/qpoint.h>

//  reads the data member Q3DSceneChangeBitField
//      Q3DScenePrivate::m_changeTracker
extern "C" Q_DECL_EXPORT
Q3DSceneChangeBitField *ritual_get_15Q3DScenePrivate15m_changeTracker(
    Q3DScenePrivate *self) {
  return &self->m_changeTracker;
}

//  writes the data member Q3DSceneChangeBitField
//      Q3DScenePrivate::m_changeTracker
extern "C" Q_DECL_EXPORT
void ritual_set_15Q3DScenePrivate15m_changeTracker(
    Q3DScenePrivate *self,
    const Q3DSceneChangeBitField *value) {
  self->m_changeTracker = *value;
}

//  reads the data member QRect Q3DScenePrivate::m_viewport
extern "C" Q_DECL_EXPORT
QRect *ritual_get_15Q3DScenePrivate10m_viewport(Q3DScenePrivate *self) {
  return &self->m_viewport;
}

//  writes the data member QRect Q3DScenePrivate::m_viewport
extern "C" Q_DECL_EXPORT
void ritual_set_15Q3DScenePrivate10m_viewport(
    Q3DScenePrivate *self,
    const QRect *value) {
  self->m_viewport = *value;
}

//  reads the data member QRect Q3DScenePrivate::m_primarySubViewport
extern "C" Q_DECL_EXPORT
QRect *ritual_get_15Q3DScenePrivate20m_primarySubViewport(
    Q3DScenePrivate *self) {
  return &self->m_primarySubViewport;
}

//  writes the data member QRect Q3DScenePrivate::m_primarySubViewport
extern "C" Q_DECL_EXPORT
void ritual_set_15Q3DScenePrivate20m_primarySubViewport(
    Q3DScenePrivate *self,
    const QRect *value) {
  self->m_primarySubViewport = *value;
}

//  reads the data member QRect Q3DScenePrivate::m_secondarySubViewport
extern "C" Q_DECL_EXPORT
QRect *ritual_get_15Q3DScenePrivate22m_secondarySubViewport(
    Q3DScenePrivate *self) {
  return &self->m_secondarySubViewport;
}

//  writes the data member QRect Q3DScenePrivate::m_secondarySubViewport
extern "C" Q_DECL_EXPORT
void ritual_set_15Q3DScenePrivate22m_secondarySubViewport(
    Q3DScenePrivate *self,
    const QRect *value) {
  self->m_secondarySubViewport = *value;
}

//  reads the data member bool Q3DScenePrivate::m_isSecondarySubviewOnTop
extern "C" Q_DECL_EXPORT
bool ritual_get_15Q3DScenePrivate25m_isSecondarySubviewOnTop(
    Q3DScenePrivate *self) {
  return self->m_isSecondarySubviewOnTop;
}

//  writes the data member bool Q3DScenePrivate::m_isSecondarySubviewOnTop
extern "C" Q_DECL_EXPORT
void ritual_set_15Q3DScenePrivate25m_isSecondarySubviewOnTop(
    Q3DScenePrivate *self,
    bool value) {
  self->m_isSecondarySubviewOnTop = value;
}

//  reads the data member qreal Q3DScenePrivate::m_devicePixelRatio
extern "C" Q_DECL_EXPORT
qreal ritual_get_15Q3DScenePrivate18m_devicePixelRatio(
    Q3DScenePrivate *self) {
  return self->m_devicePixelRatio;
}

//  writes the data member qreal Q3DScenePrivate::m_devicePixelRatio
extern "C" Q_DECL_EXPORT
void ritual_set_15Q3DScenePrivate18m_devicePixelRatio(
    Q3DScenePrivate *self,
    qreal value) {
  self->m_devicePixelRatio = value;
}

//  reads the data member bool Q3DScenePrivate::m_isUnderSideCameraEnabled
extern "C" Q_DECL_EXPORT
bool ritual_get_15Q3DScenePrivate26m_isUnderSideCameraEnabled(
    Q3DScenePrivate *self) {
  return self->m_isUnderSideCameraEnabled;
}

//  writes the data member bool Q3DScenePrivate::m_isUnderSideCameraEnabled
extern "C" Q_DECL_EXPORT
void ritual_set_15Q3DScenePrivate26m_isUnderSideCameraEnabled(
    Q3DScenePrivate *self,
    bool value) {
  self->m_isUnderSideCameraEnabled = value;
}

//  reads the data member bool Q3DScenePrivate::m_isSlicingActive
extern "C" Q_DECL_EXPORT
bool ritual_get_15Q3DScenePrivate17m_isSlicingActive(Q3DScenePrivate *self) {
  return self->m_isSlicingActive;
}

//  writes the data member bool Q3DScenePrivate::m_isSlicingActive
extern "C" Q_DECL_EXPORT
void ritual_set_15Q3DScenePrivate17m_isSlicingActive(
    Q3DScenePrivate *self,
    bool value) {
  self->m_isSlicingActive = value;
}

//  reads the data member QPoint Q3DScenePrivate::m_selectionQueryPosition
extern "C" Q_DECL_EXPORT
QPoint *ritual_get_15Q3DScenePrivate24m_selectionQueryPosition(
    Q3DScenePrivate *self) {
  return &self->m_selectionQueryPosition;
}

//  writes the data member QPoint Q3DScenePrivate::m_selectionQueryPosition
extern "C" Q_DECL_EXPORT
void ritual_set_15Q3DScenePrivate24m_selectionQueryPosition(
    Q3DScenePrivate *self,
    const QPoint *value) {
  self->m_selectionQueryPosition = *value;
}

//  reads the data member QPoint
//      Q3DScenePrivate::m_graphPositionQueryPosition
extern "C" Q_DECL_EXPORT
QPoint *ritual_get_15Q3DScenePrivate28m_graphPositionQueryPosition(
    Q3DScenePrivate *self) {
  return &self->m_graphPositionQueryPosition;
}

//  writes the data member QPoint
//      Q3DScenePrivate::m_graphPositionQueryPosition
extern "C" Q_DECL_EXPORT
void ritual_set_15Q3DScenePrivate28m_graphPositionQueryPosition(
    Q3DScenePrivate *self,
    const QPoint *value) {
  self->m_graphPositionQueryPosition = *value;
}

//  reads the data member QSize Q3DScenePrivate::m_windowSize
extern "C" Q_DECL_EXPORT
QSize *ritual_get_15Q3DScenePrivate12m_windowSize(Q3DScenePrivate *self) {
  return &self->m_windowSize;
}

//  writes the data member QSize Q3DScenePrivate::m_windowSize
extern "C" Q_DECL_EXPORT
void ritual_set_15Q3DScenePrivate12m_windowSize(
    Q3DScenePrivate *self,
    const QSize *value) {
  self->m_windowSize = *value;
}

//  reads the data member bool Q3DScenePrivate::m_sceneDirty
extern "C" Q_DECL_EXPORT
bool ritual_get_15Q3DScenePrivate12m_sceneDirty(Q3DScenePrivate *self) {
  return self->m_sceneDirty;
}

//  writes the data member bool Q3DScenePrivate::m_sceneDirty
extern "C" Q_DECL_EXPORT
void ritual_set_15Q3DScenePrivate12m_sceneDirty(
    Q3DScenePrivate *self,
    bool value) {
  self->m_sceneDirty = value;
}

//  reads the data member QRect Q3DScenePrivate::m_defaultSmallViewport
extern "C" Q_DECL_EXPORT
QRect *ritual_get_15Q3DScenePrivate22m_defaultSmallViewport(
    Q3DScenePrivate *self) {
  return &self->m_defaultSmallViewport;
}

//  writes the data member QRect Q3DScenePrivate::m_defaultSmallViewport
extern "C" Q_DECL_EXPORT
void ritual_set_15Q3DScenePrivate22m_defaultSmallViewport(
    Q3DScenePrivate *self,
    const QRect *value) {
  self->m_defaultSmallViewport = *value;
}

//  reads the data member QRect Q3DScenePrivate::m_defaultLargeViewport
extern "C" Q_DECL_EXPORT
QRect *ritual_get_15Q3DScenePrivate22m_defaultLargeViewport(
    Q3DScenePrivate *self) {
  return &self->m_defaultLargeViewport;
}

//  writes the data member QRect Q3DScenePrivate::m_defaultLargeViewport
extern "C" Q_DECL_EXPORT
void ritual_set_15Q3DScenePrivate22m_defaultLargeViewport(
    Q3DScenePrivate *self,
    const QRect *value) {
  self->m_defaultLargeViewport = *value;
}

#endif  // (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d)))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d)))

//  a Python function taken by a CuteQ3DScenePrivate, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Q3DScenePrivate(
    Q3DScenePrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQ3DScenePrivate *>(self)->take(key, call);
}

//  the QMetaType of Q3DScenePrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Q3DScenePrivate() {
  return new QMetaType(QMetaType::fromType<Q3DScenePrivate>());
}

#endif  // (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d)))
