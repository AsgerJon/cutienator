//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlModels/6.12.0/QtQmlModels/private/qqmladaptormodel_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQmlModels/qtqmlmodelsglobal.h>
#include <QtQmlModels/private/qtqmlmodelsglobal_p.h>
#if QT_CONFIG(qml_delegate_model)
#if QT_CONFIG(qml_delegate_model)
#include <QtQmlModels/private/qtqmlmodelsglobal_p.h>
#include <QtQmlModels/QtQmlModels>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlModels/private/qqmladaptormodel_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qvariant.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlModels/private/qqmldelegatemodel_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qbytearray.h>
#include <QtCore/qlist.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlModels/private/qqmladaptormodel_p.h>
#include <QtQmlModels/private/qqmldmabstractitemmodeldata_p.h>
#include <QtQmlModels/private/qqmldmlistaccessordata_p.h>
#include <QtQmlModels/private/qqmldmobjectdata_p.h>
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

//  from ../qtdeclarative/src/qmlmodels/qqmladaptormodel.cpp, line 13, as _ZN16QQmlAdaptorModel9AccessorsD1Ev
inline QQmlAdaptorModel::Accessors::~Accessors()
{
}
//  -----------------------------------------------------------------------

//  A QQmlAdaptorModel::Accessors that Python can take functions over in. Every QQmlAdaptorModel::Accessors
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(qml_delegate_model)
typedef int (*CuteQQmlAdaptorModel_AccessorsCall0)(const void *, const QQmlAdaptorModel *, int *);
#endif  // QT_CONFIG(qml_delegate_model)
#if QT_CONFIG(qml_delegate_model)
typedef int (*CuteQQmlAdaptorModel_AccessorsCall1)(const void *, const QQmlAdaptorModel *, int *);
#endif  // QT_CONFIG(qml_delegate_model)
#if QT_CONFIG(qml_delegate_model)
typedef void (*CuteQQmlAdaptorModel_AccessorsCall2)(const void *, QQmlAdaptorModel *, int *);
#endif  // QT_CONFIG(qml_delegate_model)
#if QT_CONFIG(qml_delegate_model)
typedef const QVariant * (*CuteQQmlAdaptorModel_AccessorsCall3)(const void *, const QQmlAdaptorModel *, int, const QString *, int *);
#endif  // QT_CONFIG(qml_delegate_model)
#if QT_CONFIG(qml_delegate_model)
typedef const QVariant * (*CuteQQmlAdaptorModel_AccessorsCall4)(const void *, const QQmlAdaptorModel *, int *);
#endif  // QT_CONFIG(qml_delegate_model)
#if QT_CONFIG(qml_delegate_model)
typedef const QVariant * (*CuteQQmlAdaptorModel_AccessorsCall5)(const void *, const QQmlAdaptorModel *, int, int *);
#endif  // QT_CONFIG(qml_delegate_model)
#if QT_CONFIG(qml_delegate_model)
typedef bool (*CuteQQmlAdaptorModel_AccessorsCall6)(const void *, const QQmlAdaptorModel *, int *);
#endif  // QT_CONFIG(qml_delegate_model)
#if QT_CONFIG(qml_delegate_model)
typedef void (*CuteQQmlAdaptorModel_AccessorsCall7)(const void *, QQmlAdaptorModel *, int *);
#endif  // QT_CONFIG(qml_delegate_model)
class CuteQQmlAdaptorModel_Accessors : public QQmlAdaptorModel::Accessors {
public:
  using QQmlAdaptorModel::Accessors::Accessors;
  void *taken[8] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(qml_delegate_model)
    if (!std::strcmp(key, "_ZNK16QQmlAdaptorModel9Accessors8rowCountERKS_")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(qml_delegate_model)
#if QT_CONFIG(qml_delegate_model)
    if (!std::strcmp(key, "_ZNK16QQmlAdaptorModel9Accessors11columnCountERKS_")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(qml_delegate_model)
#if QT_CONFIG(qml_delegate_model)
    if (!std::strcmp(key, "_ZNK16QQmlAdaptorModel9Accessors7cleanupERS_")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(qml_delegate_model)
#if QT_CONFIG(qml_delegate_model)
    if (!std::strcmp(key, "_ZNK16QQmlAdaptorModel9Accessors5valueERKS_iRK7QString")) {
      taken[3] = call;
      return true;
    }
#endif  // QT_CONFIG(qml_delegate_model)
#if QT_CONFIG(qml_delegate_model)
    if (!std::strcmp(key, "_ZNK16QQmlAdaptorModel9Accessors16parentModelIndexERKS_")) {
      taken[4] = call;
      return true;
    }
#endif  // QT_CONFIG(qml_delegate_model)
#if QT_CONFIG(qml_delegate_model)
    if (!std::strcmp(key, "_ZNK16QQmlAdaptorModel9Accessors10modelIndexERKS_i")) {
      taken[5] = call;
      return true;
    }
#endif  // QT_CONFIG(qml_delegate_model)
#if QT_CONFIG(qml_delegate_model)
    if (!std::strcmp(key, "_ZNK16QQmlAdaptorModel9Accessors12canFetchMoreERKS_")) {
      taken[6] = call;
      return true;
    }
#endif  // QT_CONFIG(qml_delegate_model)
#if QT_CONFIG(qml_delegate_model)
    if (!std::strcmp(key, "_ZNK16QQmlAdaptorModel9Accessors9fetchMoreERS_")) {
      taken[7] = call;
      return true;
    }
#endif  // QT_CONFIG(qml_delegate_model)
    return false;
  }

#if QT_CONFIG(qml_delegate_model)
  //  int QQmlAdaptorModel::Accessors::rowCount(const QQmlAdaptorModel &a0)
  //      const
  int rowCount(const QQmlAdaptorModel &a0) const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQQmlAdaptorModel_AccessorsCall0 cuteCall = reinterpret_cast<CuteQQmlAdaptorModel_AccessorsCall0>(taken[0]);
      int cuteGiven = cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QQmlAdaptorModel::Accessors::rowCount(a0);
  }
#endif  // QT_CONFIG(qml_delegate_model)

#if QT_CONFIG(qml_delegate_model)
  //  int QQmlAdaptorModel::Accessors::columnCount(const QQmlAdaptorModel
  //      &a0) const
  int columnCount(const QQmlAdaptorModel &a0) const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQQmlAdaptorModel_AccessorsCall1 cuteCall = reinterpret_cast<CuteQQmlAdaptorModel_AccessorsCall1>(taken[1]);
      int cuteGiven = cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QQmlAdaptorModel::Accessors::columnCount(a0);
  }
#endif  // QT_CONFIG(qml_delegate_model)

#if QT_CONFIG(qml_delegate_model)
  //  void QQmlAdaptorModel::Accessors::cleanup(QQmlAdaptorModel &a0) const
  void cleanup(QQmlAdaptorModel &a0) const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQQmlAdaptorModel_AccessorsCall2 cuteCall = reinterpret_cast<CuteQQmlAdaptorModel_AccessorsCall2>(taken[2]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QQmlAdaptorModel::Accessors::cleanup(a0);
  }
#endif  // QT_CONFIG(qml_delegate_model)

#if QT_CONFIG(qml_delegate_model)
  //  QVariant QQmlAdaptorModel::Accessors::value(const QQmlAdaptorModel
  //      &a0, int a1, const QString &a2) const
  QVariant value(
      const QQmlAdaptorModel &a0,
      int a1,
      const QString &a2) const override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQQmlAdaptorModel_AccessorsCall3 cuteCall = reinterpret_cast<CuteQQmlAdaptorModel_AccessorsCall3>(taken[3]);
      const QVariant * cuteGiven = cuteCall(this, &a0, a1, &a2, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QQmlAdaptorModel::Accessors::value(a0, a1, a2);
  }
#endif  // QT_CONFIG(qml_delegate_model)

#if QT_CONFIG(qml_delegate_model)
  //  QVariant QQmlAdaptorModel::Accessors::parentModelIndex(const
  //      QQmlAdaptorModel &a0) const
  QVariant parentModelIndex(const QQmlAdaptorModel &a0) const override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQQmlAdaptorModel_AccessorsCall4 cuteCall = reinterpret_cast<CuteQQmlAdaptorModel_AccessorsCall4>(taken[4]);
      const QVariant * cuteGiven = cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QQmlAdaptorModel::Accessors::parentModelIndex(a0);
  }
#endif  // QT_CONFIG(qml_delegate_model)

#if QT_CONFIG(qml_delegate_model)
  //  QVariant QQmlAdaptorModel::Accessors::modelIndex(const
  //      QQmlAdaptorModel &a0, int a1) const
  QVariant modelIndex(const QQmlAdaptorModel &a0, int a1) const override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQQmlAdaptorModel_AccessorsCall5 cuteCall = reinterpret_cast<CuteQQmlAdaptorModel_AccessorsCall5>(taken[5]);
      const QVariant * cuteGiven = cuteCall(this, &a0, a1, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QQmlAdaptorModel::Accessors::modelIndex(a0, a1);
  }
#endif  // QT_CONFIG(qml_delegate_model)

#if QT_CONFIG(qml_delegate_model)
  //  bool QQmlAdaptorModel::Accessors::canFetchMore(const QQmlAdaptorModel
  //      &a0) const
  bool canFetchMore(const QQmlAdaptorModel &a0) const override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQQmlAdaptorModel_AccessorsCall6 cuteCall = reinterpret_cast<CuteQQmlAdaptorModel_AccessorsCall6>(taken[6]);
      bool cuteGiven = cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QQmlAdaptorModel::Accessors::canFetchMore(a0);
  }
#endif  // QT_CONFIG(qml_delegate_model)

#if QT_CONFIG(qml_delegate_model)
  //  void QQmlAdaptorModel::Accessors::fetchMore(QQmlAdaptorModel &a0)
  //      const
  void fetchMore(QQmlAdaptorModel &a0) const override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQQmlAdaptorModel_AccessorsCall7 cuteCall = reinterpret_cast<CuteQQmlAdaptorModel_AccessorsCall7>(taken[7]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QQmlAdaptorModel::Accessors::fetchMore(a0);
  }
#endif  // QT_CONFIG(qml_delegate_model)
};

//  QQmlAdaptorModel::Accessors::Accessors()
extern "C" Q_DECL_EXPORT
QQmlAdaptorModel::Accessors *ritual_ZN16QQmlAdaptorModel9AccessorsC1Ev() {
  return new CuteQQmlAdaptorModel_Accessors();
}

//  QQmlAdaptorModel::Accessors::~Accessors()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQmlAdaptorModel9AccessorsD1Ev(
    QQmlAdaptorModel::Accessors *self) {
  delete self;
}

//  int QQmlAdaptorModel::Accessors::rowCount(const QQmlAdaptorModel &a0)
//      const
extern "C" Q_DECL_EXPORT
int ritual_ZNK16QQmlAdaptorModel9Accessors8rowCountERKS_(
    const QQmlAdaptorModel::Accessors *self,
    const QQmlAdaptorModel *a0) {
  return self->rowCount(*a0);
}

//  int QQmlAdaptorModel::Accessors::columnCount(const QQmlAdaptorModel &a0)
//      const
extern "C" Q_DECL_EXPORT
int ritual_ZNK16QQmlAdaptorModel9Accessors11columnCountERKS_(
    const QQmlAdaptorModel::Accessors *self,
    const QQmlAdaptorModel *a0) {
  return self->columnCount(*a0);
}

//  void QQmlAdaptorModel::Accessors::cleanup(QQmlAdaptorModel &a0) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK16QQmlAdaptorModel9Accessors7cleanupERS_(
    const QQmlAdaptorModel::Accessors *self,
    QQmlAdaptorModel *a0) {
  self->cleanup(*a0);
}

//  QVariant QQmlAdaptorModel::Accessors::value(const QQmlAdaptorModel &a0,
//      int a1, const QString &a2) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK16QQmlAdaptorModel9Accessors5valueERKS_iRK7QString(
    const QQmlAdaptorModel::Accessors *self,
    const QQmlAdaptorModel *a0,
    int a1,
    const QString *a2) {
  return new QVariant(self->value(*a0, a1, *a2));
}

//  QQmlDelegateModelItem
//      *QQmlAdaptorModel::Accessors::createItem(QQmlAdaptorModel &a0, const
//      QQmlRefPointer<QQmlDelegateModelItemMetaType> &a1, int a2, int a3,
//      int a4)
extern "C" Q_DECL_EXPORT
QQmlDelegateModelItem *ritual_ZN16QQmlAdaptorModel9Accessors10createItemERS_RK14QQmlRefPointerI29QQmlDelegateModelItemMetaTypeEiii(
    QQmlAdaptorModel::Accessors *self,
    QQmlAdaptorModel *a0,
    const QQmlRefPointer<QQmlDelegateModelItemMetaType> *a1,
    int a2,
    int a3,
    int a4) {
  return self->createItem(*a0, *a1, a2, a3, a4);
}

//  bool QQmlAdaptorModel::Accessors::notify(const QQmlAdaptorModel &a0,
//      const QList<QQmlDelegateModelItem *> &a1, int a2, int a3, const
//      QList<int> &a4) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK16QQmlAdaptorModel9Accessors6notifyERKS_RK5QListIP21QQmlDelegateModelItemEiiRKS3_IiE(
    const QQmlAdaptorModel::Accessors *self,
    const QQmlAdaptorModel *a0,
    const QList<QQmlDelegateModelItem *> *a1,
    int a2,
    int a3,
    const QList<int> *a4) {
  return self->notify(*a0, *a1, a2, a3, *a4);
}

//  void QQmlAdaptorModel::Accessors::replaceWatchedRoles(QQmlAdaptorModel
//      &a0, const QList<QByteArray> &a1, const QList<QByteArray> &a2) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK16QQmlAdaptorModel9Accessors19replaceWatchedRolesERS_RK5QListI10QByteArrayES6_(
    const QQmlAdaptorModel::Accessors *self,
    QQmlAdaptorModel *a0,
    const QList<QByteArray> *a1,
    const QList<QByteArray> *a2) {
  self->replaceWatchedRoles(*a0, *a1, *a2);
}

//  QVariant QQmlAdaptorModel::Accessors::parentModelIndex(const
//      QQmlAdaptorModel &a0) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK16QQmlAdaptorModel9Accessors16parentModelIndexERKS_(
    const QQmlAdaptorModel::Accessors *self,
    const QQmlAdaptorModel *a0) {
  return new QVariant(self->parentModelIndex(*a0));
}

//  QVariant QQmlAdaptorModel::Accessors::modelIndex(const QQmlAdaptorModel
//      &a0, int a1) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK16QQmlAdaptorModel9Accessors10modelIndexERKS_i(
    const QQmlAdaptorModel::Accessors *self,
    const QQmlAdaptorModel *a0,
    int a1) {
  return new QVariant(self->modelIndex(*a0, a1));
}

//  bool QQmlAdaptorModel::Accessors::canFetchMore(const QQmlAdaptorModel
//      &a0) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK16QQmlAdaptorModel9Accessors12canFetchMoreERKS_(
    const QQmlAdaptorModel::Accessors *self,
    const QQmlAdaptorModel *a0) {
  return self->canFetchMore(*a0);
}

//  void QQmlAdaptorModel::Accessors::fetchMore(QQmlAdaptorModel &a0) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK16QQmlAdaptorModel9Accessors9fetchMoreERS_(
    const QQmlAdaptorModel::Accessors *self,
    QQmlAdaptorModel *a0) {
  self->fetchMore(*a0);
}

#endif  // QT_CONFIG(qml_delegate_model)
#endif  // QT_CONFIG(qml_delegate_model)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(qml_delegate_model)
#if QT_CONFIG(qml_delegate_model)
#include <QtQml/QtQml>
#include <QtQml/private/qqmlpropertycache_p.h>

//  reads the data member QQmlPropertyCache::ConstPtr
//      QQmlAdaptorModel::Accessors::propertyCache
extern "C" Q_DECL_EXPORT
QQmlPropertyCache::ConstPtr *ritual_get_16QQmlAdaptorModel9Accessors13propertyCache(
    QQmlAdaptorModel::Accessors *self) {
  return &self->propertyCache;
}

//  writes the data member QQmlPropertyCache::ConstPtr
//      QQmlAdaptorModel::Accessors::propertyCache
extern "C" Q_DECL_EXPORT
void ritual_set_16QQmlAdaptorModel9Accessors13propertyCache(
    QQmlAdaptorModel::Accessors *self,
    const QQmlPropertyCache::ConstPtr *value) {
  self->propertyCache = *value;
}

#endif  // QT_CONFIG(qml_delegate_model)
#endif  // QT_CONFIG(qml_delegate_model)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(qml_delegate_model)
#if QT_CONFIG(qml_delegate_model)

//  int QQmlAdaptorModel::Accessors::rowCount(const QQmlAdaptorModel &a0)
//      const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK16QQmlAdaptorModel9Accessors8rowCountERKS_(
    const QQmlAdaptorModel::Accessors *self,
    const QQmlAdaptorModel *a0) {
  return self->QQmlAdaptorModel::Accessors::rowCount(*a0);
}

//  int QQmlAdaptorModel::Accessors::columnCount(const QQmlAdaptorModel &a0)
//      const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK16QQmlAdaptorModel9Accessors11columnCountERKS_(
    const QQmlAdaptorModel::Accessors *self,
    const QQmlAdaptorModel *a0) {
  return self->QQmlAdaptorModel::Accessors::columnCount(*a0);
}

//  void QQmlAdaptorModel::Accessors::cleanup(QQmlAdaptorModel &a0) const
extern "C" Q_DECL_EXPORT
void ritual_own_ZNK16QQmlAdaptorModel9Accessors7cleanupERS_(
    const QQmlAdaptorModel::Accessors *self,
    QQmlAdaptorModel *a0) {
  self->QQmlAdaptorModel::Accessors::cleanup(*a0);
}

//  QVariant QQmlAdaptorModel::Accessors::value(const QQmlAdaptorModel &a0,
//      int a1, const QString &a2) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_own_ZNK16QQmlAdaptorModel9Accessors5valueERKS_iRK7QString(
    const QQmlAdaptorModel::Accessors *self,
    const QQmlAdaptorModel *a0,
    int a1,
    const QString *a2) {
  return new QVariant(
      self->QQmlAdaptorModel::Accessors::value(
          *a0,
          a1,
          *a2));
}

//  QVariant QQmlAdaptorModel::Accessors::parentModelIndex(const
//      QQmlAdaptorModel &a0) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_own_ZNK16QQmlAdaptorModel9Accessors16parentModelIndexERKS_(
    const QQmlAdaptorModel::Accessors *self,
    const QQmlAdaptorModel *a0) {
  return new QVariant(
      self->QQmlAdaptorModel::Accessors::parentModelIndex(
          *a0));
}

//  QVariant QQmlAdaptorModel::Accessors::modelIndex(const QQmlAdaptorModel
//      &a0, int a1) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_own_ZNK16QQmlAdaptorModel9Accessors10modelIndexERKS_i(
    const QQmlAdaptorModel::Accessors *self,
    const QQmlAdaptorModel *a0,
    int a1) {
  return new QVariant(
      self->QQmlAdaptorModel::Accessors::modelIndex(
          *a0,
          a1));
}

//  bool QQmlAdaptorModel::Accessors::canFetchMore(const QQmlAdaptorModel
//      &a0) const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK16QQmlAdaptorModel9Accessors12canFetchMoreERKS_(
    const QQmlAdaptorModel::Accessors *self,
    const QQmlAdaptorModel *a0) {
  return self->QQmlAdaptorModel::Accessors::canFetchMore(*a0);
}

//  void QQmlAdaptorModel::Accessors::fetchMore(QQmlAdaptorModel &a0) const
extern "C" Q_DECL_EXPORT
void ritual_own_ZNK16QQmlAdaptorModel9Accessors9fetchMoreERS_(
    const QQmlAdaptorModel::Accessors *self,
    QQmlAdaptorModel *a0) {
  self->QQmlAdaptorModel::Accessors::fetchMore(*a0);
}

//  a Python function taken by a CuteQQmlAdaptorModel_Accessors, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQmlAdaptorModel_Accessors(
    QQmlAdaptorModel::Accessors *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQmlAdaptorModel_Accessors *>(self)->take(key, call);
}

//  the QMetaType of QQmlAdaptorModel::Accessors, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlAdaptorModel_Accessors() {
  return new QMetaType(QMetaType::fromType<QQmlAdaptorModel::Accessors>());
}

#endif  // QT_CONFIG(qml_delegate_model)
#endif  // QT_CONFIG(qml_delegate_model)
