//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DCore/6.12.0/Qt3DCore/private/qabstractserviceprovider_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DCore/private/qt3dcore_global_p.h>
#include <Qt3DCore/Qt3DCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DCore/private/qabstractserviceprovider_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <cstring>

//  A Qt3DCore::QAbstractServiceProviderPrivate that Python can take functions over in. Every Qt3DCore::QAbstractServiceProviderPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQt3DCore_QAbstractServiceProviderPrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQt3DCore_QAbstractServiceProviderPrivate : public Qt3DCore::QAbstractServiceProviderPrivate {
public:
  using Qt3DCore::QAbstractServiceProviderPrivate::QAbstractServiceProviderPrivate;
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
      CuteQt3DCore_QAbstractServiceProviderPrivateCall0 cuteCall = reinterpret_cast<CuteQt3DCore_QAbstractServiceProviderPrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  Qt3DCore::QAbstractServiceProviderPrivate::QAbstractServiceProviderPrivat
//      e(int type, const QString &description)
extern "C" Q_DECL_EXPORT
Qt3DCore::QAbstractServiceProviderPrivate *ritual_ZN8Qt3DCore31QAbstractServiceProviderPrivateC1EiRK7QString(
    int type,
    const QString *description) {
  return new CuteQt3DCore_QAbstractServiceProviderPrivate(
      type,
      *description);
}

//  QAbstractServiceProvider
//      *Qt3DCore::QAbstractServiceProviderPrivate::q_func()
extern "C" Q_DECL_EXPORT
Qt3DCore::QAbstractServiceProvider *ritual_ZN8Qt3DCore31QAbstractServiceProviderPrivate6q_funcEv(
    Qt3DCore::QAbstractServiceProviderPrivate *self) {
  return self->q_func();
}

//  const QAbstractServiceProvider
//      *Qt3DCore::QAbstractServiceProviderPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const Qt3DCore::QAbstractServiceProvider *ritual_ZNK8Qt3DCore31QAbstractServiceProviderPrivate6q_funcEv(
    const Qt3DCore::QAbstractServiceProviderPrivate *self) {
  return self->q_func();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member int
//      Qt3DCore::QAbstractServiceProviderPrivate::m_type
extern "C" Q_DECL_EXPORT
int ritual_get_8Qt3DCore31QAbstractServiceProviderPrivate6m_type(
    Qt3DCore::QAbstractServiceProviderPrivate *self) {
  return self->m_type;
}

//  writes the data member int
//      Qt3DCore::QAbstractServiceProviderPrivate::m_type
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore31QAbstractServiceProviderPrivate6m_type(
    Qt3DCore::QAbstractServiceProviderPrivate *self,
    int value) {
  self->m_type = value;
}

//  reads the data member QString
//      Qt3DCore::QAbstractServiceProviderPrivate::m_description
extern "C" Q_DECL_EXPORT
QString *ritual_get_8Qt3DCore31QAbstractServiceProviderPrivate13m_description(
    Qt3DCore::QAbstractServiceProviderPrivate *self) {
  return new QString(self->m_description);
}

//  writes the data member QString
//      Qt3DCore::QAbstractServiceProviderPrivate::m_description
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore31QAbstractServiceProviderPrivate13m_description(
    Qt3DCore::QAbstractServiceProviderPrivate *self,
    const QString *value) {
  self->m_description = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  a Python function taken by a
//      CuteQt3DCore_QAbstractServiceProviderPrivate, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DCore_QAbstractServiceProviderPrivate(
    Qt3DCore::QAbstractServiceProviderPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DCore_QAbstractServiceProviderPrivate *>(self)->take(key, call);
}

//  the QMetaType of Qt3DCore::QAbstractServiceProviderPrivate, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DCore_QAbstractServiceProviderPrivate() {
  return new QMetaType(QMetaType::fromType<Qt3DCore::QAbstractServiceProviderPrivate>());
}
