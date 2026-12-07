//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlModels/6.12.0/QtQmlModels/private/qqmlfiltercompositor_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCore/qglobal.h>
#include <QtQmlModels/qtqmlmodelsglobal.h>
#include <QtQmlModels/private/qtqmlmodelsglobal_p.h>
#if QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)
#include <QtQmlModels/private/qtqmlmodelsglobal_p.h>
#if QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)
#include <QtQmlModels/QtQmlModels>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlModels/private/qqmlfiltercompositor_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#endif
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlModels/private/qqmlfiltercompositor_p.h>
#include <QtQmlModels/private/qqmlsortfilterproxymodel_p.h>
#include <cstring>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdeclarative/src/qmlmodels/sfpm/filters/qqmlfiltercompositor.cpp, line 34, as _ZN27QQmlFilterCompositorPrivate4initEv
inline void QQmlFilterCompositorPrivate::init()
{
    Q_Q(QQmlFilterCompositor);
    m_sfpmModel = qobject_cast<QQmlSortFilterProxyModel *>(q->parent());
}
//  -----------------------------------------------------------------------

//  A QQmlFilterCompositorPrivate that Python can take functions over in. Every QQmlFilterCompositorPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQQmlFilterCompositorPrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQQmlFilterCompositorPrivate : public QQmlFilterCompositorPrivate {
public:
  using QQmlFilterCompositorPrivate::QQmlFilterCompositorPrivate;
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
      CuteQQmlFilterCompositorPrivateCall0 cuteCall = reinterpret_cast<CuteQQmlFilterCompositorPrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QQmlFilterCompositor *QQmlFilterCompositorPrivate::q_func()
extern "C" Q_DECL_EXPORT
QQmlFilterCompositor *ritual_ZN27QQmlFilterCompositorPrivate6q_funcEv(
    QQmlFilterCompositorPrivate *self) {
  return self->q_func();
}

//  const QQmlFilterCompositor *QQmlFilterCompositorPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QQmlFilterCompositor *ritual_ZNK27QQmlFilterCompositorPrivate6q_funcEv(
    const QQmlFilterCompositorPrivate *self) {
  return self->q_func();
}

//  void QQmlFilterCompositorPrivate::init()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QQmlFilterCompositorPrivate4initEv(
    QQmlFilterCompositorPrivate *self) {
  self->init();
}

#endif  // QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)
#include <QtQmlModels/private/qqmlfilterbase_p.h>
#include <QtCore/qlist.h>

//  QQmlFilterCompositorPrivate::QQmlFilterCompositorPrivate()
extern "C" Q_DECL_EXPORT
QQmlFilterCompositorPrivate *ritual_ZN27QQmlFilterCompositorPrivateC1Ev() {
  return new CuteQQmlFilterCompositorPrivate();
}

//  reads the data member QList<QQmlFilterBase *>
//      QQmlFilterCompositorPrivate::m_filters
extern "C" Q_DECL_EXPORT
QList<QQmlFilterBase *> *ritual_get_27QQmlFilterCompositorPrivate9m_filters(
    QQmlFilterCompositorPrivate *self) {
  return &self->m_filters;
}

//  writes the data member QList<QQmlFilterBase *>
//      QQmlFilterCompositorPrivate::m_filters
extern "C" Q_DECL_EXPORT
void ritual_set_27QQmlFilterCompositorPrivate9m_filters(
    QQmlFilterCompositorPrivate *self,
    const QList<QQmlFilterBase *> *value) {
  self->m_filters = *value;
}

//  reads the data member QList<QQmlFilterBase *>
//      QQmlFilterCompositorPrivate::m_effectiveFilters
extern "C" Q_DECL_EXPORT
QList<QQmlFilterBase *> *ritual_get_27QQmlFilterCompositorPrivate18m_effectiveFilters(
    QQmlFilterCompositorPrivate *self) {
  return &self->m_effectiveFilters;
}

//  writes the data member QList<QQmlFilterBase *>
//      QQmlFilterCompositorPrivate::m_effectiveFilters
extern "C" Q_DECL_EXPORT
void ritual_set_27QQmlFilterCompositorPrivate18m_effectiveFilters(
    QQmlFilterCompositorPrivate *self,
    const QList<QQmlFilterBase *> *value) {
  self->m_effectiveFilters = *value;
}

//  reads the data member QQmlSortFilterProxyModel *
//      QQmlFilterCompositorPrivate::m_sfpmModel
extern "C" Q_DECL_EXPORT
QQmlSortFilterProxyModel *ritual_get_27QQmlFilterCompositorPrivate11m_sfpmModel(
    QQmlFilterCompositorPrivate *self) {
  return self->m_sfpmModel;
}

//  writes the data member QQmlSortFilterProxyModel *
//      QQmlFilterCompositorPrivate::m_sfpmModel
extern "C" Q_DECL_EXPORT
void ritual_set_27QQmlFilterCompositorPrivate11m_sfpmModel(
    QQmlFilterCompositorPrivate *self,
    QQmlSortFilterProxyModel *value) {
  self->m_sfpmModel = value;
}

#endif  // QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)

//  a Python function taken by a CuteQQmlFilterCompositorPrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQmlFilterCompositorPrivate(
    QQmlFilterCompositorPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQmlFilterCompositorPrivate *>(self)->take(key, call);
}

//  the QMetaType of QQmlFilterCompositorPrivate, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlFilterCompositorPrivate() {
  return new QMetaType(QMetaType::fromType<QQmlFilterCompositorPrivate>());
}

#endif  // QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)
