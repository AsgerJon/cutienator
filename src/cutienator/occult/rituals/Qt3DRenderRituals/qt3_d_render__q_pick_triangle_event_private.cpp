//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/qpicktriangleevent_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/qpicktriangleevent_p.h>
#include <cstring>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  A Qt3DRender::QPickTriangleEventPrivate that Python can take functions over in. Every Qt3DRender::QPickTriangleEventPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQt3DRender_QPickTriangleEventPrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQt3DRender_QPickTriangleEventPrivate : public Qt3DRender::QPickTriangleEventPrivate {
public:
  using Qt3DRender::QPickTriangleEventPrivate::QPickTriangleEventPrivate;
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
      CuteQt3DRender_QPickTriangleEventPrivateCall0 cuteCall = reinterpret_cast<CuteQt3DRender_QPickTriangleEventPrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  Qt3DRender::QPickTriangleEventPrivate::QPickTriangleEventPrivate()
extern "C" Q_DECL_EXPORT
Qt3DRender::QPickTriangleEventPrivate *ritual_ZN10Qt3DRender25QPickTriangleEventPrivateC1Ev() {
  return new CuteQt3DRender_QPickTriangleEventPrivate();
}

//  const QPickTriangleEventPrivate
//      *Qt3DRender::QPickTriangleEventPrivate::get(const QPickTriangleEvent
//      *ev)
extern "C" Q_DECL_EXPORT
const Qt3DRender::QPickTriangleEventPrivate *ritual_ZN10Qt3DRender25QPickTriangleEventPrivate3getEPKNS_18QPickTriangleEventE(
    const Qt3DRender::QPickTriangleEvent *ev) {
  return Qt3DRender::QPickTriangleEventPrivate::get(ev);
}

//  QPickTriangleEvent *Qt3DRender::QPickTriangleEventPrivate::clone() const
extern "C" Q_DECL_EXPORT
Qt3DRender::QPickTriangleEvent *ritual_ZNK10Qt3DRender25QPickTriangleEventPrivate5cloneEv(
    const Qt3DRender::QPickTriangleEventPrivate *self) {
  return self->clone();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtGui/qvectornd.h>

//  reads the data member uint
//      Qt3DRender::QPickTriangleEventPrivate::m_triangleIndex
extern "C" Q_DECL_EXPORT
uint ritual_get_10Qt3DRender25QPickTriangleEventPrivate15m_triangleIndex(
    Qt3DRender::QPickTriangleEventPrivate *self) {
  return self->m_triangleIndex;
}

//  writes the data member uint
//      Qt3DRender::QPickTriangleEventPrivate::m_triangleIndex
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender25QPickTriangleEventPrivate15m_triangleIndex(
    Qt3DRender::QPickTriangleEventPrivate *self,
    uint value) {
  self->m_triangleIndex = value;
}

//  reads the data member uint
//      Qt3DRender::QPickTriangleEventPrivate::m_vertex1Index
extern "C" Q_DECL_EXPORT
uint ritual_get_10Qt3DRender25QPickTriangleEventPrivate14m_vertex1Index(
    Qt3DRender::QPickTriangleEventPrivate *self) {
  return self->m_vertex1Index;
}

//  writes the data member uint
//      Qt3DRender::QPickTriangleEventPrivate::m_vertex1Index
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender25QPickTriangleEventPrivate14m_vertex1Index(
    Qt3DRender::QPickTriangleEventPrivate *self,
    uint value) {
  self->m_vertex1Index = value;
}

//  reads the data member uint
//      Qt3DRender::QPickTriangleEventPrivate::m_vertex2Index
extern "C" Q_DECL_EXPORT
uint ritual_get_10Qt3DRender25QPickTriangleEventPrivate14m_vertex2Index(
    Qt3DRender::QPickTriangleEventPrivate *self) {
  return self->m_vertex2Index;
}

//  writes the data member uint
//      Qt3DRender::QPickTriangleEventPrivate::m_vertex2Index
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender25QPickTriangleEventPrivate14m_vertex2Index(
    Qt3DRender::QPickTriangleEventPrivate *self,
    uint value) {
  self->m_vertex2Index = value;
}

//  reads the data member uint
//      Qt3DRender::QPickTriangleEventPrivate::m_vertex3Index
extern "C" Q_DECL_EXPORT
uint ritual_get_10Qt3DRender25QPickTriangleEventPrivate14m_vertex3Index(
    Qt3DRender::QPickTriangleEventPrivate *self) {
  return self->m_vertex3Index;
}

//  writes the data member uint
//      Qt3DRender::QPickTriangleEventPrivate::m_vertex3Index
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender25QPickTriangleEventPrivate14m_vertex3Index(
    Qt3DRender::QPickTriangleEventPrivate *self,
    uint value) {
  self->m_vertex3Index = value;
}

//  reads the data member QVector3D
//      Qt3DRender::QPickTriangleEventPrivate::m_uvw
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_10Qt3DRender25QPickTriangleEventPrivate5m_uvw(
    Qt3DRender::QPickTriangleEventPrivate *self) {
  return &self->m_uvw;
}

//  writes the data member QVector3D
//      Qt3DRender::QPickTriangleEventPrivate::m_uvw
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender25QPickTriangleEventPrivate5m_uvw(
    Qt3DRender::QPickTriangleEventPrivate *self,
    const QVector3D *value) {
  self->m_uvw = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  a Python function taken by a CuteQt3DRender_QPickTriangleEventPrivate,
//      for the function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DRender_QPickTriangleEventPrivate(
    Qt3DRender::QPickTriangleEventPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DRender_QPickTriangleEventPrivate *>(self)->take(key, call);
}

//  the QMetaType of Qt3DRender::QPickTriangleEventPrivate, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_QPickTriangleEventPrivate() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::QPickTriangleEventPrivate>());
}
