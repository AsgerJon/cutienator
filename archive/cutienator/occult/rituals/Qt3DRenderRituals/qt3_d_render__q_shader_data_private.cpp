//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/qshaderdata_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/qshaderdata_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>

//  A Qt3DRender::QShaderDataPrivate that Python can take functions over in. Every Qt3DRender::QShaderDataPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQt3DRender_QShaderDataPrivateCall0)(const void *, Qt3DCore::QScene *, int *);
typedef void (*CuteQt3DRender_QShaderDataPrivateCall1)(const void *, int *);
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQt3DRender_QShaderDataPrivateCall2)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQt3DRender_QShaderDataPrivate : public Qt3DRender::QShaderDataPrivate {
public:
  using Qt3DRender::QShaderDataPrivate::QShaderDataPrivate;
  void *taken[3] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN8Qt3DCore12QNodePrivate8setSceneEPNS_6QSceneE")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN8Qt3DCore12QNodePrivate6updateEv")) {
      taken[1] = call;
      return true;
    }
#if !defined(QT_NO_DEBUG_STREAM)
    if (!std::strcmp(key, "_ZNK14QObjectPrivate18writeToDebugStreamER6QDebug")) {
      taken[2] = call;
      return true;
    }
#endif  // !defined(QT_NO_DEBUG_STREAM)
    return false;
  }

  //  void Qt3DCore::QNodePrivate::setScene(QScene *scene)
  void setScene(Qt3DCore::QScene *scene) override {
    if (taken[0]) {
      int handled = 0;
      CuteQt3DRender_QShaderDataPrivateCall0 call = reinterpret_cast<CuteQt3DRender_QShaderDataPrivateCall0>(taken[0]);
      call(this, scene, &handled);
      if (handled) return;
    }
    Qt3DCore::QNodePrivate::setScene(scene);
  }

  //  void Qt3DCore::QNodePrivate::update()
  void update() override {
    if (taken[1]) {
      int handled = 0;
      CuteQt3DRender_QShaderDataPrivateCall1 call = reinterpret_cast<CuteQt3DRender_QShaderDataPrivateCall1>(taken[1]);
      call(this, &handled);
      if (handled) return;
    }
    Qt3DCore::QNodePrivate::update();
  }

#if !defined(QT_NO_DEBUG_STREAM)
  //  void QObjectPrivate::writeToDebugStream(QDebug &a0) const
  void writeToDebugStream(QDebug &a0) const override {
    if (taken[2]) {
      int handled = 0;
      CuteQt3DRender_QShaderDataPrivateCall2 call = reinterpret_cast<CuteQt3DRender_QShaderDataPrivateCall2>(taken[2]);
      call(this, &a0, &handled);
      if (handled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  Qt3DRender::QShaderDataPrivate::QShaderDataPrivate()
extern "C" Q_DECL_EXPORT
Qt3DRender::QShaderDataPrivate *ritual_ZN10Qt3DRender18QShaderDataPrivateC1Ev() {
  return new CuteQt3DRender_QShaderDataPrivate();
}

//  Qt3DRender::QShaderDataPrivate::QShaderDataPrivate(PropertyReaderInterfac
//      ePtr reader)
extern "C" Q_DECL_EXPORT
Qt3DRender::QShaderDataPrivate *ritual_ZN10Qt3DRender18QShaderDataPrivateC1E14QSharedPointerINS_23PropertyReaderInterfaceEE(
    const Qt3DRender::PropertyReaderInterfacePtr *reader) {
  return new CuteQt3DRender_QShaderDataPrivate(*reader);
}

//  QShaderData *Qt3DRender::QShaderDataPrivate::q_func()
extern "C" Q_DECL_EXPORT
Qt3DRender::QShaderData *ritual_ZN10Qt3DRender18QShaderDataPrivate6q_funcEv(
    Qt3DRender::QShaderDataPrivate *self) {
  return self->q_func();
}

//  const QShaderData *Qt3DRender::QShaderDataPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const Qt3DRender::QShaderData *ritual_ZNK10Qt3DRender18QShaderDataPrivate6q_funcEv(
    const Qt3DRender::QShaderDataPrivate *self) {
  return self->q_func();
}

//  a Python function taken by a CuteQt3DRender_QShaderDataPrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DRender_QShaderDataPrivate(
    Qt3DRender::QShaderDataPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DRender_QShaderDataPrivate *>(self)->take(key, call);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <Qt3DRender/qshaderdata.h>

//  reads the data member PropertyReaderInterfacePtr
//      Qt3DRender::QShaderDataPrivate::m_propertyReader
extern "C" Q_DECL_EXPORT
QSharedPointer<Qt3DRender::PropertyReaderInterface> *ritual_get_10Qt3DRender18QShaderDataPrivate16m_propertyReader(
    Qt3DRender::QShaderDataPrivate *self) {
  return new QSharedPointer<Qt3DRender::PropertyReaderInterface>(self->m_propertyReader);
}

//  writes the data member PropertyReaderInterfacePtr
//      Qt3DRender::QShaderDataPrivate::m_propertyReader
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender18QShaderDataPrivate16m_propertyReader(
    Qt3DRender::QShaderDataPrivate *self,
    const QSharedPointer<Qt3DRender::PropertyReaderInterface> *value) {
  self->m_propertyReader = value ? *value : QSharedPointer<Qt3DRender::PropertyReaderInterface>();
}

//  a QSharedPointer<Qt3DRender::PropertyReaderInterface> Python holds (get)
extern "C" Q_DECL_EXPORT
Qt3DRender::PropertyReaderInterface *ritual_get_Qt3DRender_QShaderDataPrivate__qsp_Qt3DRender_PropertyReaderInterface(
    QSharedPointer<Qt3DRender::PropertyReaderInterface> *self) {
  return self->get();
}

//  a QSharedPointer<Qt3DRender::PropertyReaderInterface> Python holds
//      (share)
extern "C" Q_DECL_EXPORT
QSharedPointer<Qt3DRender::PropertyReaderInterface> *ritual_share_Qt3DRender_QShaderDataPrivate__qsp_Qt3DRender_PropertyReaderInterface(
    Qt3DRender::PropertyReaderInterface *self) {
  return new QSharedPointer<Qt3DRender::PropertyReaderInterface>(self);
}

//  a QSharedPointer<Qt3DRender::PropertyReaderInterface> Python holds (drop)
extern "C" Q_DECL_EXPORT
void ritual_drop_Qt3DRender_QShaderDataPrivate__qsp_Qt3DRender_PropertyReaderInterface(
    QSharedPointer<Qt3DRender::PropertyReaderInterface> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::QShaderDataPrivate, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_QShaderDataPrivate() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::QShaderDataPrivate>());
}
