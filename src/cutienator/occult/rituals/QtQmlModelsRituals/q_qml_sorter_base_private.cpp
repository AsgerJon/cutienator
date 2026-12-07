//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlModels/6.12.0/QtQmlModels/private/qqmlsorterbase_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/qglobal.h>
#include <QtQmlModels/qtqmlmodelsglobal.h>
#include <QtQmlModels/private/qtqmlmodelsglobal_p.h>
#if QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)
#include <QtQmlModels/private/qtqmlmodelsglobal_p.h>
#if QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)
#include <QtQmlModels/QtQmlModels>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlModels/private/qqmlsorterbase_p.h>
#include <cstring>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#endif

//  A QQmlSorterBasePrivate that Python can take functions over in. Every QQmlSorterBasePrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQQmlSorterBasePrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQQmlSorterBasePrivate : public QQmlSorterBasePrivate {
public:
  using QQmlSorterBasePrivate::QQmlSorterBasePrivate;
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
      CuteQQmlSorterBasePrivateCall0 cuteCall = reinterpret_cast<CuteQQmlSorterBasePrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QQmlSorterBase *QQmlSorterBasePrivate::q_func()
extern "C" Q_DECL_EXPORT
QQmlSorterBase *ritual_ZN21QQmlSorterBasePrivate6q_funcEv(
    QQmlSorterBasePrivate *self) {
  return self->q_func();
}

//  const QQmlSorterBase *QQmlSorterBasePrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QQmlSorterBase *ritual_ZNK21QQmlSorterBasePrivate6q_funcEv(
    const QQmlSorterBasePrivate *self) {
  return self->q_func();
}

//  QQmlSorterBasePrivate::QQmlSorterBasePrivate()
extern "C" Q_DECL_EXPORT
QQmlSorterBasePrivate *ritual_ZN21QQmlSorterBasePrivateC1Ev() {
  return new CuteQQmlSorterBasePrivate();
}

//  QQmlSorterBasePrivate::~QQmlSorterBasePrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQmlSorterBasePrivateD1Ev(QQmlSorterBasePrivate *self) {
  delete self;
}

#endif  // QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)

//  reads the data member bool QQmlSorterBasePrivate::m_enabled
extern "C" Q_DECL_EXPORT
bool ritual_get_21QQmlSorterBasePrivate9m_enabled(
    QQmlSorterBasePrivate *self) {
  return self->m_enabled;
}

//  writes the data member bool QQmlSorterBasePrivate::m_enabled
extern "C" Q_DECL_EXPORT
void ritual_set_21QQmlSorterBasePrivate9m_enabled(
    QQmlSorterBasePrivate *self,
    bool value) {
  self->m_enabled = value;
}

//  reads the data member Qt::SortOrder QQmlSorterBasePrivate::m_sortOrder
extern "C" Q_DECL_EXPORT
Qt::SortOrder ritual_get_21QQmlSorterBasePrivate11m_sortOrder(
    QQmlSorterBasePrivate *self) {
  return self->m_sortOrder;
}

//  writes the data member Qt::SortOrder QQmlSorterBasePrivate::m_sortOrder
extern "C" Q_DECL_EXPORT
void ritual_set_21QQmlSorterBasePrivate11m_sortOrder(
    QQmlSorterBasePrivate *self,
    Qt::SortOrder value) {
  self->m_sortOrder = value;
}

//  reads the data member int QQmlSorterBasePrivate::m_sorterPriority
extern "C" Q_DECL_EXPORT
int ritual_get_21QQmlSorterBasePrivate16m_sorterPriority(
    QQmlSorterBasePrivate *self) {
  return self->m_sorterPriority;
}

//  writes the data member int QQmlSorterBasePrivate::m_sorterPriority
extern "C" Q_DECL_EXPORT
void ritual_set_21QQmlSorterBasePrivate16m_sorterPriority(
    QQmlSorterBasePrivate *self,
    int value) {
  self->m_sorterPriority = value;
}

//  reads the data member int QQmlSorterBasePrivate::m_sortColumn
extern "C" Q_DECL_EXPORT
int ritual_get_21QQmlSorterBasePrivate12m_sortColumn(
    QQmlSorterBasePrivate *self) {
  return self->m_sortColumn;
}

//  writes the data member int QQmlSorterBasePrivate::m_sortColumn
extern "C" Q_DECL_EXPORT
void ritual_set_21QQmlSorterBasePrivate12m_sortColumn(
    QQmlSorterBasePrivate *self,
    int value) {
  self->m_sortColumn = value;
}

#endif  // QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)

//  a Python function taken by a CuteQQmlSorterBasePrivate, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQmlSorterBasePrivate(
    QQmlSorterBasePrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQmlSorterBasePrivate *>(self)->take(key, call);
}

//  the QMetaType of QQmlSorterBasePrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlSorterBasePrivate() {
  return new QMetaType(QMetaType::fromType<QQmlSorterBasePrivate>());
}

#endif  // QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)
