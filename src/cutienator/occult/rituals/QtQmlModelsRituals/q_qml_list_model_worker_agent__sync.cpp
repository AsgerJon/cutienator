//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlModels/6.12.0/QtQmlModels/private/qqmllistmodelworkeragent_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQmlModels/qtqmlmodelsglobal.h>
#include <QtQmlModels/6.12.0/QtQmlModels/private/qtqmlmodelsglobal_p.h>
#if QT_CONFIG(qml_list_model)
#if QT_CONFIG(qml_list_model)
#include <QtQmlModels/6.12.0/QtQmlModels/private/qtqmlmodelsglobal_p.h>
#include <QtQmlModels/QtQmlModels>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlModels/6.12.0/QtQmlModels/private/qqmllistmodelworkeragent_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlModels/private/qqmllistmodelworkeragent_p.h>
#include <QtQmlModels/private/qqmllistmodel_p_p.h>
#include <QtQml/private/qqmldata_p.h>
#include <QtQml/private/qqmlengine_p.h>
#include <QtQml/qqmlinfo.h>
#include <QtCore/qcoreevent.h>
#include <QtCore/qcoreapplication.h>
#include <QtCore/qdebug.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdeclarative/src/qmlmodels/qqmllistmodelworkeragent.cpp, line 18, as _ZN24QQmlListModelWorkerAgent4SyncD1Ev
inline QQmlListModelWorkerAgent::Sync::~Sync()
{
}
//  -----------------------------------------------------------------------

//  A QQmlListModelWorkerAgent::Sync that Python can take functions over in. Every QQmlListModelWorkerAgent::Sync
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQQmlListModelWorkerAgent_SyncCall0)(const void *, bool, int *);
typedef void * (*CuteQQmlListModelWorkerAgent_SyncCall1)(const void *, int *);
class CuteQQmlListModelWorkerAgent_Sync : public QQmlListModelWorkerAgent::Sync {
public:
  using QQmlListModelWorkerAgent::Sync::Sync;
  void *taken[2] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN6QEvent11setAcceptedEb")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK6QEvent5cloneEv")) {
      taken[1] = call;
      return true;
    }
    return false;
  }

  //  void QEvent::setAccepted(bool accepted)
  void setAccepted(bool accepted) override {
    if (taken[0]) {
      int handled = 0;
      CuteQQmlListModelWorkerAgent_SyncCall0 call = reinterpret_cast<CuteQQmlListModelWorkerAgent_SyncCall0>(taken[0]);
      call(this, accepted, &handled);
      if (handled) return;
    }
    QEvent::setAccepted(accepted);
  }

  //  QEvent *QEvent::clone() const
  QEvent *clone() const override {
    if (taken[1]) {
      int handled = 0;
      CuteQQmlListModelWorkerAgent_SyncCall1 call = reinterpret_cast<CuteQQmlListModelWorkerAgent_SyncCall1>(taken[1]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QEvent *>(given);
    }
    return QEvent::clone();
  }
};

//  QQmlListModelWorkerAgent::Sync::Sync(QQmlListModel *l)
extern "C" Q_DECL_EXPORT
QQmlListModelWorkerAgent::Sync *ritual_ZN24QQmlListModelWorkerAgent4SyncC1EP13QQmlListModel(
    QQmlListModel *l) {
  return new CuteQQmlListModelWorkerAgent_Sync(l);
}

//  QQmlListModelWorkerAgent::Sync::~Sync()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QQmlListModelWorkerAgent4SyncD1Ev(
    QQmlListModelWorkerAgent::Sync *self) {
  delete self;
}

//  reads the data member QQmlListModel *
//      QQmlListModelWorkerAgent::Sync::list
extern "C" Q_DECL_EXPORT
QQmlListModel *ritual_get_24QQmlListModelWorkerAgent4Sync4list(
    QQmlListModelWorkerAgent::Sync *self) {
  return self->list;
}

//  writes the data member QQmlListModel *
//      QQmlListModelWorkerAgent::Sync::list
extern "C" Q_DECL_EXPORT
void ritual_set_24QQmlListModelWorkerAgent4Sync4list(
    QQmlListModelWorkerAgent::Sync *self,
    QQmlListModel *value) {
  self->list = value;
}

//  a Python function taken by a CuteQQmlListModelWorkerAgent_Sync, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQmlListModelWorkerAgent_Sync(
    QQmlListModelWorkerAgent::Sync *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQmlListModelWorkerAgent_Sync *>(self)->take(key, call);
}

#endif  // QT_CONFIG(qml_list_model)
#endif  // QT_CONFIG(qml_list_model)
