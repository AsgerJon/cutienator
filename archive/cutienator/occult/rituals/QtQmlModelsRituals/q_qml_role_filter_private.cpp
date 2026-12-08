//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlModels/6.12.0/QtQmlModels/private/qqmlrolefilter_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/qglobal.h>
#include <QtQmlModels/qtqmlmodelsglobal.h>
#include <QtQmlModels/private/qtqmlmodelsglobal_p.h>
#if QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)
#include <QtQmlModels/private/qtqmlmodelsglobal_p.h>
#if QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)
#include <QtQmlModels/QtQmlModels>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlModels/private/qqmlrolefilter_p.h>
#include <cstring>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#endif

//  A QQmlRoleFilterPrivate that Python can take functions over in. Every QQmlRoleFilterPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQQmlRoleFilterPrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQQmlRoleFilterPrivate : public QQmlRoleFilterPrivate {
public:
  using QQmlRoleFilterPrivate::QQmlRoleFilterPrivate;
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
      CuteQQmlRoleFilterPrivateCall0 cuteCall = reinterpret_cast<CuteQQmlRoleFilterPrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QQmlRoleFilter *QQmlRoleFilterPrivate::q_func()
extern "C" Q_DECL_EXPORT
QQmlRoleFilter *ritual_ZN21QQmlRoleFilterPrivate6q_funcEv(
    QQmlRoleFilterPrivate *self) {
  return self->q_func();
}

//  const QQmlRoleFilter *QQmlRoleFilterPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QQmlRoleFilter *ritual_ZNK21QQmlRoleFilterPrivate6q_funcEv(
    const QQmlRoleFilterPrivate *self) {
  return self->q_func();
}

#endif  // QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)
#include <QtCore/qstring.h>

//  QQmlRoleFilterPrivate::QQmlRoleFilterPrivate()
extern "C" Q_DECL_EXPORT
QQmlRoleFilterPrivate *ritual_ZN21QQmlRoleFilterPrivateC1Ev() {
  return new CuteQQmlRoleFilterPrivate();
}

//  reads the data member QString QQmlRoleFilterPrivate::m_roleName
extern "C" Q_DECL_EXPORT
QString *ritual_get_21QQmlRoleFilterPrivate10m_roleName(
    QQmlRoleFilterPrivate *self) {
  return new QString(self->m_roleName);
}

//  writes the data member QString QQmlRoleFilterPrivate::m_roleName
extern "C" Q_DECL_EXPORT
void ritual_set_21QQmlRoleFilterPrivate10m_roleName(
    QQmlRoleFilterPrivate *self,
    const QString *value) {
  self->m_roleName = *value;
}

//  reads the data member bool QQmlRoleFilterPrivate::m_roleNameValidated
extern "C" Q_DECL_EXPORT
bool ritual_get_21QQmlRoleFilterPrivate19m_roleNameValidated(
    QQmlRoleFilterPrivate *self) {
  return self->m_roleNameValidated;
}

//  writes the data member bool QQmlRoleFilterPrivate::m_roleNameValidated
extern "C" Q_DECL_EXPORT
void ritual_set_21QQmlRoleFilterPrivate19m_roleNameValidated(
    QQmlRoleFilterPrivate *self,
    bool value) {
  self->m_roleNameValidated = value;
}

#endif  // QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)

//  a Python function taken by a CuteQQmlRoleFilterPrivate, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQmlRoleFilterPrivate(
    QQmlRoleFilterPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQmlRoleFilterPrivate *>(self)->take(key, call);
}

//  the QMetaType of QQmlRoleFilterPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlRoleFilterPrivate() {
  return new QMetaType(QMetaType::fromType<QQmlRoleFilterPrivate>());
}

#endif  // QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)
