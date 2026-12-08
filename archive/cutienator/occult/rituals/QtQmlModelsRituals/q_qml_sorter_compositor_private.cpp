//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlModels/6.12.0/QtQmlModels/private/qqmlsortercompositor_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCore/qglobal.h>
#include <QtQmlModels/qtqmlmodelsglobal.h>
#include <QtQmlModels/private/qtqmlmodelsglobal_p.h>
#if QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)
#include <QtQmlModels/private/qtqmlmodelsglobal_p.h>
#if QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)
#include <QtQmlModels/QtQmlModels>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlModels/private/qqmlsortercompositor_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#endif
#include <QtCore/QPointer>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlModels/private/qqmlsortercompositor_p.h>
#include <QtQmlModels/private/qqmlsortfilterproxymodel_p_p.h>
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

//  from ../qtdeclarative/src/qmlmodels/sfpm/sorters/qqmlsortercompositor.cpp, line 30, as _ZN27QQmlSorterCompositorPrivate4initEv
inline void QQmlSorterCompositorPrivate::init()
{
    Q_Q(QQmlSorterCompositor);
    m_sfpmModel = qobject_cast<QQmlSortFilterProxyModel *>(q->parent());
}

//  from ../qtdeclarative/src/qmlmodels/sfpm/sorters/qqmlsortercompositor.cpp, line 196, as _ZN27QQmlSorterCompositorPrivate16setPrimarySorterEP14QQmlSorterBase
inline void QQmlSorterCompositorPrivate::setPrimarySorter(QQmlSorterBase *sorter)
{
    if (sorter == nullptr ||
        (std::find(m_sorters.constBegin(), m_sorters.constEnd(), sorter) != m_sorters.constEnd())) {
        m_primarySorter = sorter;
        if (m_primarySorter && m_primarySorter->enabled()) {
            m_sfpmModel->setPrimarySortOrder(m_primarySorter->sortOrder());
            m_sfpmModel->setPrimarySortColumn(m_primarySorter->column());
            return;
        }
    }
    resetPrimarySorter();
}

//  from ../qtdeclarative/src/qmlmodels/sfpm/sorters/qqmlsortercompositor.cpp, line 210, as _ZN27QQmlSorterCompositorPrivate18resetPrimarySorterEv
inline void QQmlSorterCompositorPrivate::resetPrimarySorter()
{
    if (!m_primarySorter) {
        if (!m_effectiveSorters.isEmpty()) {
            // Set the primary sort column and its order to the proxy model
            const auto *sorter = m_effectiveSorters.at(0);
            m_sfpmModel->setPrimarySortOrder(sorter->sortOrder());
            m_sfpmModel->setPrimarySortColumn(sorter->column());
        } else {
            // By default reset the  sort order to ascending order and the
            // column to 0
            m_sfpmModel->setPrimarySortOrder(Qt::AscendingOrder);
            m_sfpmModel->setPrimarySortColumn(0);
        }
    }
}
//  -----------------------------------------------------------------------

//  A QQmlSorterCompositorPrivate that Python can take functions over in. Every QQmlSorterCompositorPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQQmlSorterCompositorPrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQQmlSorterCompositorPrivate : public QQmlSorterCompositorPrivate {
public:
  using QQmlSorterCompositorPrivate::QQmlSorterCompositorPrivate;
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
      CuteQQmlSorterCompositorPrivateCall0 cuteCall = reinterpret_cast<CuteQQmlSorterCompositorPrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QQmlSorterCompositor *QQmlSorterCompositorPrivate::q_func()
extern "C" Q_DECL_EXPORT
QQmlSorterCompositor *ritual_ZN27QQmlSorterCompositorPrivate6q_funcEv(
    QQmlSorterCompositorPrivate *self) {
  return self->q_func();
}

//  const QQmlSorterCompositor *QQmlSorterCompositorPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QQmlSorterCompositor *ritual_ZNK27QQmlSorterCompositorPrivate6q_funcEv(
    const QQmlSorterCompositorPrivate *self) {
  return self->q_func();
}

//  void QQmlSorterCompositorPrivate::init()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QQmlSorterCompositorPrivate4initEv(
    QQmlSorterCompositorPrivate *self) {
  self->init();
}

//  void QQmlSorterCompositorPrivate::setPrimarySorter(QQmlSorterBase
//      *sorter)
extern "C" Q_DECL_EXPORT
void ritual_ZN27QQmlSorterCompositorPrivate16setPrimarySorterEP14QQmlSorterBase(
    QQmlSorterCompositorPrivate *self,
    QQmlSorterBase *sorter) {
  self->setPrimarySorter(sorter);
}

//  QPointer<QQmlSorterBase> QQmlSorterCompositorPrivate::primarySorter()
//      const
extern "C" Q_DECL_EXPORT
QPointer<QQmlSorterBase> *ritual_ZNK27QQmlSorterCompositorPrivate13primarySorterEv(
    const QQmlSorterCompositorPrivate *self) {
  return new QPointer<QQmlSorterBase>(self->primarySorter());
}

//  void QQmlSorterCompositorPrivate::resetPrimarySorter()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QQmlSorterCompositorPrivate18resetPrimarySorterEv(
    QQmlSorterCompositorPrivate *self) {
  self->resetPrimarySorter();
}

//  a QPointer<QQmlSorterBase> a ritual of QQmlSorterCompositorPrivate gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QQmlSorterCompositorPrivate__QPointer_QQmlSorterBase(
    QPointer<QQmlSorterBase> *self) {
  delete self;
}

#endif  // QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)
#include <QtQmlModels/private/qqmlsorterbase_p.h>
#include <QtCore/qlist.h>

//  QQmlSorterCompositorPrivate::QQmlSorterCompositorPrivate()
extern "C" Q_DECL_EXPORT
QQmlSorterCompositorPrivate *ritual_ZN27QQmlSorterCompositorPrivateC1Ev() {
  return new CuteQQmlSorterCompositorPrivate();
}

//  reads the data member QList<QQmlSorterBase *>
//      QQmlSorterCompositorPrivate::m_sorters
extern "C" Q_DECL_EXPORT
QList<QQmlSorterBase *> *ritual_get_27QQmlSorterCompositorPrivate9m_sorters(
    QQmlSorterCompositorPrivate *self) {
  return &self->m_sorters;
}

//  writes the data member QList<QQmlSorterBase *>
//      QQmlSorterCompositorPrivate::m_sorters
extern "C" Q_DECL_EXPORT
void ritual_set_27QQmlSorterCompositorPrivate9m_sorters(
    QQmlSorterCompositorPrivate *self,
    const QList<QQmlSorterBase *> *value) {
  self->m_sorters = *value;
}

//  reads the data member QList<QQmlSorterBase *>
//      QQmlSorterCompositorPrivate::m_effectiveSorters
extern "C" Q_DECL_EXPORT
QList<QQmlSorterBase *> *ritual_get_27QQmlSorterCompositorPrivate18m_effectiveSorters(
    QQmlSorterCompositorPrivate *self) {
  return &self->m_effectiveSorters;
}

//  writes the data member QList<QQmlSorterBase *>
//      QQmlSorterCompositorPrivate::m_effectiveSorters
extern "C" Q_DECL_EXPORT
void ritual_set_27QQmlSorterCompositorPrivate18m_effectiveSorters(
    QQmlSorterCompositorPrivate *self,
    const QList<QQmlSorterBase *> *value) {
  self->m_effectiveSorters = *value;
}

//  reads the data member QQmlSortFilterProxyModel *
//      QQmlSorterCompositorPrivate::m_sfpmModel
extern "C" Q_DECL_EXPORT
QQmlSortFilterProxyModel *ritual_get_27QQmlSorterCompositorPrivate11m_sfpmModel(
    QQmlSorterCompositorPrivate *self) {
  return self->m_sfpmModel;
}

//  writes the data member QQmlSortFilterProxyModel *
//      QQmlSorterCompositorPrivate::m_sfpmModel
extern "C" Q_DECL_EXPORT
void ritual_set_27QQmlSorterCompositorPrivate11m_sfpmModel(
    QQmlSorterCompositorPrivate *self,
    QQmlSortFilterProxyModel *value) {
  self->m_sfpmModel = value;
}

#endif  // QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)

//  reads the data member QPointer<QQmlSorterBase>
//      QQmlSorterCompositorPrivate::m_primarySorter
extern "C" Q_DECL_EXPORT
QQmlSorterBase *ritual_get_27QQmlSorterCompositorPrivate15m_primarySorter(
    QQmlSorterCompositorPrivate *self) {
  return (self->m_primarySorter).data();
}

//  writes the data member QPointer<QQmlSorterBase>
//      QQmlSorterCompositorPrivate::m_primarySorter
extern "C" Q_DECL_EXPORT
void ritual_set_27QQmlSorterCompositorPrivate15m_primarySorter(
    QQmlSorterCompositorPrivate *self,
    QQmlSorterBase *value) {
  self->m_primarySorter = QPointer<QQmlSorterBase>(value);
}

#endif  // QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)

//  a Python function taken by a CuteQQmlSorterCompositorPrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQmlSorterCompositorPrivate(
    QQmlSorterCompositorPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQmlSorterCompositorPrivate *>(self)->take(key, call);
}

//  the QMetaType of QQmlSorterCompositorPrivate, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlSorterCompositorPrivate() {
  return new QMetaType(QMetaType::fromType<QQmlSorterCompositorPrivate>());
}

#endif  // QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)
