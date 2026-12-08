//  Written by dev_tooling.RitualGenerator from the records of
//  QtGraphs/6.12.0/QtGraphs/private/qitemmodelbardataproxy_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtGraphs/qgraphsglobal.h>
#include <QtGraphs/private/qgraphsglobal_p.h>
#if (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_bars3d))
#include <QtGraphs/private/qgraphsglobal_p.h>
#include <QtGraphs/QtGraphs>
#include <QtGraphs/qitemmodelbardataproxy.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGraphs/private/qitemmodelbardataproxy_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGraphs/private/baritemmodelhandler_p.h>
#include <QtGraphs/private/qbar3dseries_p.h>
#include <QtGraphs/private/qbar3dseries_p.h>
#include <QtGraphs/private/qbardataproxy_p.h>
#include <QtGraphs/private/qgraphs3dlogging_p.h>
#include <QtGraphs/private/baritemmodelhandler_p.h>
#include <QtGraphs/private/qitemmodelbardataproxy_p.h>
#include <QtGraphs/private/qgraphs3dlogging_p.h>
#include <QtGraphs/private/abstractitemmodelhandler_p.h>
#include <QtGraphs/private/qabstract3dseries_p.h>
#include <QtGraphs/private/qabstractdataproxy_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtgraphs/src/graphs3d/data/baritemmodelhandler.cpp, line 30, as _ZN19BarItemModelHandlerC1EP22QItemModelBarDataProxyP7QObject
inline BarItemModelHandler::BarItemModelHandler(QItemModelBarDataProxy *proxy, QObject *parent)
    : AbstractItemModelHandler(parent)
    , m_proxy(proxy)
    , m_proxyArray(0)
    , m_columnCount(0)
    , m_valueRole(noRoleIndex)
    , m_rotationRole(noRoleIndex)
    , m_haveValuePattern(false)
    , m_haveRotationPattern(false)
{}

//  from ../qtgraphs/src/graphs3d/data/qbardataproxy.cpp, line 698, as _ZN20QBarDataProxyPrivate9setSeriesEP17QAbstract3DSeries
inline void QBarDataProxyPrivate::setSeries(QAbstract3DSeries *series)
{
    Q_Q(QBarDataProxy);
    QAbstractDataProxyPrivate::setSeries(series);
    QBar3DSeries *barSeries = static_cast<QBar3DSeries *>(series);
    emit q->seriesChanged(barSeries);
}

//  from ../qtgraphs/src/graphs3d/data/qbardataproxy.cpp, line 545, as _ZN20QBarDataProxyPrivateC2Ev
inline QBarDataProxyPrivate::QBarDataProxyPrivate()
    : QAbstractDataProxyPrivate(QAbstractDataProxy::DataType::Bar)
{}

//  from ../qtgraphs/src/graphs3d/data/qbardataproxy.cpp, line 549, as _ZN20QBarDataProxyPrivateD2Ev
inline QBarDataProxyPrivate::~QBarDataProxyPrivate() {}

//  from ../qtgraphs/src/graphs3d/data/qitemmodelbardataproxy.cpp, line 1093, as _ZN29QItemModelBarDataProxyPrivateD2Ev
inline QItemModelBarDataProxyPrivate::~QItemModelBarDataProxyPrivate()
{
    delete m_itemModelHandler;
}

//  from ../qtgraphs/src/graphs3d/data/abstractitemmodelhandler.cpp, line 10, as _ZN24AbstractItemModelHandlerC2EP7QObject
inline AbstractItemModelHandler::AbstractItemModelHandler(QObject *parent)
    : QObject(parent)
    , resolvePending(0)
    , m_fullReset(true)
{
    m_resolveTimer.setSingleShot(true);
    QObject::connect(&m_resolveTimer,
                     &QTimer::timeout,
                     this,
                     &AbstractItemModelHandler::handlePendingResolve);
}

//  from ../qtgraphs/src/graphs3d/data/abstractitemmodelhandler.cpp, line 22, as _ZN24AbstractItemModelHandlerD2Ev
inline AbstractItemModelHandler::~AbstractItemModelHandler() {}

//  from ../qtgraphs/src/graphs3d/data/qabstractdataproxy.cpp, line 89, as _ZN25QAbstractDataProxyPrivate9setSeriesEP17QAbstract3DSeries
inline void QAbstractDataProxyPrivate::setSeries(QAbstract3DSeries *series)
{
    Q_Q(QAbstractDataProxy);
    q->setParent(series);
    m_series = series;
}

//  from ../qtgraphs/src/graphs3d/data/qabstractdataproxy.cpp, line 82, as _ZN25QAbstractDataProxyPrivateC2EN18QAbstractDataProxy8DataTypeE
inline QAbstractDataProxyPrivate::QAbstractDataProxyPrivate(QAbstractDataProxy::DataType type)
    : m_type(type)
    , m_series(0)
{}

//  from ../qtgraphs/src/graphs3d/data/qabstractdataproxy.cpp, line 87, as _ZN25QAbstractDataProxyPrivateD2Ev
inline QAbstractDataProxyPrivate::~QAbstractDataProxyPrivate() {}
//  -----------------------------------------------------------------------

//  A QItemModelBarDataProxyPrivate that Python can take functions over in. Every QItemModelBarDataProxyPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQItemModelBarDataProxyPrivateCall0)(const void *, QAbstract3DSeries *, int *);
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQItemModelBarDataProxyPrivateCall1)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQItemModelBarDataProxyPrivate : public QItemModelBarDataProxyPrivate {
public:
  using QItemModelBarDataProxyPrivate::QItemModelBarDataProxyPrivate;
  void *taken[2] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN25QAbstractDataProxyPrivate9setSeriesEP17QAbstract3DSeries")) {
      taken[0] = call;
      return true;
    }
#if !defined(QT_NO_DEBUG_STREAM)
    if (!std::strcmp(key, "_ZNK14QObjectPrivate18writeToDebugStreamER6QDebug")) {
      taken[1] = call;
      return true;
    }
#endif  // !defined(QT_NO_DEBUG_STREAM)
    return false;
  }

  //  void QBarDataProxyPrivate::setSeries(QAbstract3DSeries *series)
  void setSeries(QAbstract3DSeries *series) override {
    if (taken[0]) {
      int handled = 0;
      CuteQItemModelBarDataProxyPrivateCall0 call = reinterpret_cast<CuteQItemModelBarDataProxyPrivateCall0>(taken[0]);
      call(this, series, &handled);
      if (handled) return;
    }
    QBarDataProxyPrivate::setSeries(series);
  }

#if !defined(QT_NO_DEBUG_STREAM)
  //  void QObjectPrivate::writeToDebugStream(QDebug &a0) const
  void writeToDebugStream(QDebug &a0) const override {
    if (taken[1]) {
      int handled = 0;
      CuteQItemModelBarDataProxyPrivateCall1 call = reinterpret_cast<CuteQItemModelBarDataProxyPrivateCall1>(taken[1]);
      call(this, &a0, &handled);
      if (handled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QItemModelBarDataProxy *QItemModelBarDataProxyPrivate::q_func()
extern "C" Q_DECL_EXPORT
QItemModelBarDataProxy *ritual_ZN29QItemModelBarDataProxyPrivate6q_funcEv(
    QItemModelBarDataProxyPrivate *self) {
  return self->q_func();
}

//  const QItemModelBarDataProxy *QItemModelBarDataProxyPrivate::q_func()
//      const
extern "C" Q_DECL_EXPORT
const QItemModelBarDataProxy *ritual_ZNK29QItemModelBarDataProxyPrivate6q_funcEv(
    const QItemModelBarDataProxyPrivate *self) {
  return self->q_func();
}

//  QItemModelBarDataProxyPrivate::~QItemModelBarDataProxyPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN29QItemModelBarDataProxyPrivateD1Ev(
    QItemModelBarDataProxyPrivate *self) {
  delete self;
}

//  a Python function taken by a CuteQItemModelBarDataProxyPrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QItemModelBarDataProxyPrivate(
    QItemModelBarDataProxyPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQItemModelBarDataProxyPrivate *>(self)->take(key, call);
}

#endif  // (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_bars3d))

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_bars3d))
#include <QtCore/qstring.h>
#include <QtCore/qregularexpression.h>
#include <QtCore/qlist.h>

//  reads the data member BarItemModelHandler *
//      QItemModelBarDataProxyPrivate::m_itemModelHandler
extern "C" Q_DECL_EXPORT
BarItemModelHandler *ritual_get_29QItemModelBarDataProxyPrivate18m_itemModelHandler(
    QItemModelBarDataProxyPrivate *self) {
  return self->m_itemModelHandler;
}

//  writes the data member BarItemModelHandler *
//      QItemModelBarDataProxyPrivate::m_itemModelHandler
extern "C" Q_DECL_EXPORT
void ritual_set_29QItemModelBarDataProxyPrivate18m_itemModelHandler(
    QItemModelBarDataProxyPrivate *self,
    BarItemModelHandler *value) {
  self->m_itemModelHandler = value;
}

//  reads the data member QString QItemModelBarDataProxyPrivate::m_rowRole
extern "C" Q_DECL_EXPORT
QString *ritual_get_29QItemModelBarDataProxyPrivate9m_rowRole(
    QItemModelBarDataProxyPrivate *self) {
  return new QString(self->m_rowRole);
}

//  writes the data member QString QItemModelBarDataProxyPrivate::m_rowRole
extern "C" Q_DECL_EXPORT
void ritual_set_29QItemModelBarDataProxyPrivate9m_rowRole(
    QItemModelBarDataProxyPrivate *self,
    const QString *value) {
  self->m_rowRole = *value;
}

//  reads the data member QString QItemModelBarDataProxyPrivate::m_columnRole
extern "C" Q_DECL_EXPORT
QString *ritual_get_29QItemModelBarDataProxyPrivate12m_columnRole(
    QItemModelBarDataProxyPrivate *self) {
  return new QString(self->m_columnRole);
}

//  writes the data member QString
//      QItemModelBarDataProxyPrivate::m_columnRole
extern "C" Q_DECL_EXPORT
void ritual_set_29QItemModelBarDataProxyPrivate12m_columnRole(
    QItemModelBarDataProxyPrivate *self,
    const QString *value) {
  self->m_columnRole = *value;
}

//  reads the data member QString QItemModelBarDataProxyPrivate::m_valueRole
extern "C" Q_DECL_EXPORT
QString *ritual_get_29QItemModelBarDataProxyPrivate11m_valueRole(
    QItemModelBarDataProxyPrivate *self) {
  return new QString(self->m_valueRole);
}

//  writes the data member QString QItemModelBarDataProxyPrivate::m_valueRole
extern "C" Q_DECL_EXPORT
void ritual_set_29QItemModelBarDataProxyPrivate11m_valueRole(
    QItemModelBarDataProxyPrivate *self,
    const QString *value) {
  self->m_valueRole = *value;
}

//  reads the data member QString
//      QItemModelBarDataProxyPrivate::m_rotationRole
extern "C" Q_DECL_EXPORT
QString *ritual_get_29QItemModelBarDataProxyPrivate14m_rotationRole(
    QItemModelBarDataProxyPrivate *self) {
  return new QString(self->m_rotationRole);
}

//  writes the data member QString
//      QItemModelBarDataProxyPrivate::m_rotationRole
extern "C" Q_DECL_EXPORT
void ritual_set_29QItemModelBarDataProxyPrivate14m_rotationRole(
    QItemModelBarDataProxyPrivate *self,
    const QString *value) {
  self->m_rotationRole = *value;
}

//  reads the data member QStringList
//      QItemModelBarDataProxyPrivate::m_rowCategories
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_29QItemModelBarDataProxyPrivate15m_rowCategories(
    QItemModelBarDataProxyPrivate *self) {
  return &self->m_rowCategories;
}

//  writes the data member QStringList
//      QItemModelBarDataProxyPrivate::m_rowCategories
extern "C" Q_DECL_EXPORT
void ritual_set_29QItemModelBarDataProxyPrivate15m_rowCategories(
    QItemModelBarDataProxyPrivate *self,
    const QList<QString> *value) {
  self->m_rowCategories = *value;
}

//  reads the data member QStringList
//      QItemModelBarDataProxyPrivate::m_columnCategories
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_29QItemModelBarDataProxyPrivate18m_columnCategories(
    QItemModelBarDataProxyPrivate *self) {
  return &self->m_columnCategories;
}

//  writes the data member QStringList
//      QItemModelBarDataProxyPrivate::m_columnCategories
extern "C" Q_DECL_EXPORT
void ritual_set_29QItemModelBarDataProxyPrivate18m_columnCategories(
    QItemModelBarDataProxyPrivate *self,
    const QList<QString> *value) {
  self->m_columnCategories = *value;
}

//  reads the data member bool
//      QItemModelBarDataProxyPrivate::m_useModelCategories
extern "C" Q_DECL_EXPORT
bool ritual_get_29QItemModelBarDataProxyPrivate20m_useModelCategories(
    QItemModelBarDataProxyPrivate *self) {
  return self->m_useModelCategories;
}

//  writes the data member bool
//      QItemModelBarDataProxyPrivate::m_useModelCategories
extern "C" Q_DECL_EXPORT
void ritual_set_29QItemModelBarDataProxyPrivate20m_useModelCategories(
    QItemModelBarDataProxyPrivate *self,
    bool value) {
  self->m_useModelCategories = value;
}

//  reads the data member bool
//      QItemModelBarDataProxyPrivate::m_autoRowCategories
extern "C" Q_DECL_EXPORT
bool ritual_get_29QItemModelBarDataProxyPrivate19m_autoRowCategories(
    QItemModelBarDataProxyPrivate *self) {
  return self->m_autoRowCategories;
}

//  writes the data member bool
//      QItemModelBarDataProxyPrivate::m_autoRowCategories
extern "C" Q_DECL_EXPORT
void ritual_set_29QItemModelBarDataProxyPrivate19m_autoRowCategories(
    QItemModelBarDataProxyPrivate *self,
    bool value) {
  self->m_autoRowCategories = value;
}

//  reads the data member bool
//      QItemModelBarDataProxyPrivate::m_autoColumnCategories
extern "C" Q_DECL_EXPORT
bool ritual_get_29QItemModelBarDataProxyPrivate22m_autoColumnCategories(
    QItemModelBarDataProxyPrivate *self) {
  return self->m_autoColumnCategories;
}

//  writes the data member bool
//      QItemModelBarDataProxyPrivate::m_autoColumnCategories
extern "C" Q_DECL_EXPORT
void ritual_set_29QItemModelBarDataProxyPrivate22m_autoColumnCategories(
    QItemModelBarDataProxyPrivate *self,
    bool value) {
  self->m_autoColumnCategories = value;
}

//  reads the data member QRegularExpression
//      QItemModelBarDataProxyPrivate::m_rowRolePattern
extern "C" Q_DECL_EXPORT
QRegularExpression *ritual_get_29QItemModelBarDataProxyPrivate16m_rowRolePattern(
    QItemModelBarDataProxyPrivate *self) {
  return &self->m_rowRolePattern;
}

//  writes the data member QRegularExpression
//      QItemModelBarDataProxyPrivate::m_rowRolePattern
extern "C" Q_DECL_EXPORT
void ritual_set_29QItemModelBarDataProxyPrivate16m_rowRolePattern(
    QItemModelBarDataProxyPrivate *self,
    const QRegularExpression *value) {
  self->m_rowRolePattern = *value;
}

//  reads the data member QRegularExpression
//      QItemModelBarDataProxyPrivate::m_columnRolePattern
extern "C" Q_DECL_EXPORT
QRegularExpression *ritual_get_29QItemModelBarDataProxyPrivate19m_columnRolePattern(
    QItemModelBarDataProxyPrivate *self) {
  return &self->m_columnRolePattern;
}

//  writes the data member QRegularExpression
//      QItemModelBarDataProxyPrivate::m_columnRolePattern
extern "C" Q_DECL_EXPORT
void ritual_set_29QItemModelBarDataProxyPrivate19m_columnRolePattern(
    QItemModelBarDataProxyPrivate *self,
    const QRegularExpression *value) {
  self->m_columnRolePattern = *value;
}

//  reads the data member QRegularExpression
//      QItemModelBarDataProxyPrivate::m_valueRolePattern
extern "C" Q_DECL_EXPORT
QRegularExpression *ritual_get_29QItemModelBarDataProxyPrivate18m_valueRolePattern(
    QItemModelBarDataProxyPrivate *self) {
  return &self->m_valueRolePattern;
}

//  writes the data member QRegularExpression
//      QItemModelBarDataProxyPrivate::m_valueRolePattern
extern "C" Q_DECL_EXPORT
void ritual_set_29QItemModelBarDataProxyPrivate18m_valueRolePattern(
    QItemModelBarDataProxyPrivate *self,
    const QRegularExpression *value) {
  self->m_valueRolePattern = *value;
}

//  reads the data member QRegularExpression
//      QItemModelBarDataProxyPrivate::m_rotationRolePattern
extern "C" Q_DECL_EXPORT
QRegularExpression *ritual_get_29QItemModelBarDataProxyPrivate21m_rotationRolePattern(
    QItemModelBarDataProxyPrivate *self) {
  return &self->m_rotationRolePattern;
}

//  writes the data member QRegularExpression
//      QItemModelBarDataProxyPrivate::m_rotationRolePattern
extern "C" Q_DECL_EXPORT
void ritual_set_29QItemModelBarDataProxyPrivate21m_rotationRolePattern(
    QItemModelBarDataProxyPrivate *self,
    const QRegularExpression *value) {
  self->m_rotationRolePattern = *value;
}

//  reads the data member QString
//      QItemModelBarDataProxyPrivate::m_rowRoleReplace
extern "C" Q_DECL_EXPORT
QString *ritual_get_29QItemModelBarDataProxyPrivate16m_rowRoleReplace(
    QItemModelBarDataProxyPrivate *self) {
  return new QString(self->m_rowRoleReplace);
}

//  writes the data member QString
//      QItemModelBarDataProxyPrivate::m_rowRoleReplace
extern "C" Q_DECL_EXPORT
void ritual_set_29QItemModelBarDataProxyPrivate16m_rowRoleReplace(
    QItemModelBarDataProxyPrivate *self,
    const QString *value) {
  self->m_rowRoleReplace = *value;
}

//  reads the data member QString
//      QItemModelBarDataProxyPrivate::m_columnRoleReplace
extern "C" Q_DECL_EXPORT
QString *ritual_get_29QItemModelBarDataProxyPrivate19m_columnRoleReplace(
    QItemModelBarDataProxyPrivate *self) {
  return new QString(self->m_columnRoleReplace);
}

//  writes the data member QString
//      QItemModelBarDataProxyPrivate::m_columnRoleReplace
extern "C" Q_DECL_EXPORT
void ritual_set_29QItemModelBarDataProxyPrivate19m_columnRoleReplace(
    QItemModelBarDataProxyPrivate *self,
    const QString *value) {
  self->m_columnRoleReplace = *value;
}

//  reads the data member QString
//      QItemModelBarDataProxyPrivate::m_valueRoleReplace
extern "C" Q_DECL_EXPORT
QString *ritual_get_29QItemModelBarDataProxyPrivate18m_valueRoleReplace(
    QItemModelBarDataProxyPrivate *self) {
  return new QString(self->m_valueRoleReplace);
}

//  writes the data member QString
//      QItemModelBarDataProxyPrivate::m_valueRoleReplace
extern "C" Q_DECL_EXPORT
void ritual_set_29QItemModelBarDataProxyPrivate18m_valueRoleReplace(
    QItemModelBarDataProxyPrivate *self,
    const QString *value) {
  self->m_valueRoleReplace = *value;
}

//  reads the data member QString
//      QItemModelBarDataProxyPrivate::m_rotationRoleReplace
extern "C" Q_DECL_EXPORT
QString *ritual_get_29QItemModelBarDataProxyPrivate21m_rotationRoleReplace(
    QItemModelBarDataProxyPrivate *self) {
  return new QString(self->m_rotationRoleReplace);
}

//  writes the data member QString
//      QItemModelBarDataProxyPrivate::m_rotationRoleReplace
extern "C" Q_DECL_EXPORT
void ritual_set_29QItemModelBarDataProxyPrivate21m_rotationRoleReplace(
    QItemModelBarDataProxyPrivate *self,
    const QString *value) {
  self->m_rotationRoleReplace = *value;
}

//  reads the data member QItemModelBarDataProxy::MultiMatchBehavior
//      QItemModelBarDataProxyPrivate::m_multiMatchBehavior
extern "C" Q_DECL_EXPORT
QItemModelBarDataProxy::MultiMatchBehavior ritual_get_29QItemModelBarDataProxyPrivate20m_multiMatchBehavior(
    QItemModelBarDataProxyPrivate *self) {
  return self->m_multiMatchBehavior;
}

//  writes the data member QItemModelBarDataProxy::MultiMatchBehavior
//      QItemModelBarDataProxyPrivate::m_multiMatchBehavior
extern "C" Q_DECL_EXPORT
void ritual_set_29QItemModelBarDataProxyPrivate20m_multiMatchBehavior(
    QItemModelBarDataProxyPrivate *self,
    QItemModelBarDataProxy::MultiMatchBehavior value) {
  self->m_multiMatchBehavior = value;
}

#endif  // (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_bars3d))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_bars3d))

//  the QMetaType of QItemModelBarDataProxyPrivate, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QItemModelBarDataProxyPrivate() {
  return new QMetaType(QMetaType::fromType<QItemModelBarDataProxyPrivate>());
}

#endif  // (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_bars3d))
