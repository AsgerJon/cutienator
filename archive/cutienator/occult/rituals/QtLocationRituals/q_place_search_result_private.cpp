//  Written by dev_tooling.RitualGenerator from the records of
//  QtLocation/6.12.0/QtLocation/private/qplacesearchresult_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtLocation/private/qlocationglobal_p.h>
#include <QtLocation/QtLocation>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLocation/private/qplacesearchresult_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLocation/qplacesearchresult.h>
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLocation/qplacesearchresult.h>
#include <QtLocation/private/qplacesearchresult_p.h>
#include <QtLocation/qplaceresult.h>
#include <QtCore/qnumeric.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtlocation/src/location/places/qplacesearchresult.cpp, line 27, as _ZNK25QPlaceSearchResultPrivate7compareEPKS_
inline bool QPlaceSearchResultPrivate::compare(const QPlaceSearchResultPrivate *other) const
{
    return title == other->title
            && icon == other->icon;
}
//  -----------------------------------------------------------------------

//  A QPlaceSearchResultPrivate that Python can take functions over in. Every QPlaceSearchResultPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef bool (*CuteQPlaceSearchResultPrivateCall0)(const void *, const QPlaceSearchResultPrivate *, int *);
typedef void * (*CuteQPlaceSearchResultPrivateCall1)(const void *, int *);
typedef int (*CuteQPlaceSearchResultPrivateCall2)(const void *, int *);
class CuteQPlaceSearchResultPrivate : public QPlaceSearchResultPrivate {
public:
  using QPlaceSearchResultPrivate::QPlaceSearchResultPrivate;
  CuteQPlaceSearchResultPrivate(const QPlaceSearchResultPrivate & other) : QPlaceSearchResultPrivate(other) {}
  void *taken[3] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK25QPlaceSearchResultPrivate7compareEPKS_")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK25QPlaceSearchResultPrivate5cloneEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK25QPlaceSearchResultPrivate4typeEv")) {
      taken[2] = call;
      return true;
    }
    return false;
  }

  //  bool QPlaceSearchResultPrivate::compare(const
  //      QPlaceSearchResultPrivate *other) const
  bool compare(const QPlaceSearchResultPrivate *other) const override {
    if (taken[0]) {
      int handled = 0;
      CuteQPlaceSearchResultPrivateCall0 call = reinterpret_cast<CuteQPlaceSearchResultPrivateCall0>(taken[0]);
      bool given = call(this, other, &handled);
      if (handled) return given;
    }
    return QPlaceSearchResultPrivate::compare(other);
  }

  //  QPlaceSearchResultPrivate *QPlaceSearchResultPrivate::clone() const
  QPlaceSearchResultPrivate *clone() const override {
    if (taken[1]) {
      int handled = 0;
      CuteQPlaceSearchResultPrivateCall1 call = reinterpret_cast<CuteQPlaceSearchResultPrivateCall1>(taken[1]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QPlaceSearchResultPrivate *>(given);
    }
    return QPlaceSearchResultPrivate::clone();
  }

  //  QPlaceSearchResult::SearchResultType
  //      QPlaceSearchResultPrivate::type() const
  QPlaceSearchResult::SearchResultType type() const override {
    if (taken[2]) {
      int handled = 0;
      CuteQPlaceSearchResultPrivateCall2 call = reinterpret_cast<CuteQPlaceSearchResultPrivateCall2>(taken[2]);
      int given = call(this, &handled);
      if (handled) return static_cast<QPlaceSearchResult::SearchResultType>(given);
    }
    return QPlaceSearchResultPrivate::type();
  }
};

//  QPlaceSearchResultPrivate::QPlaceSearchResultPrivate()
extern "C" Q_DECL_EXPORT
QPlaceSearchResultPrivate *ritual_ZN25QPlaceSearchResultPrivateC1Ev() {
  return new CuteQPlaceSearchResultPrivate();
}

//  QPlaceSearchResultPrivate::~QPlaceSearchResultPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QPlaceSearchResultPrivateD1Ev(
    QPlaceSearchResultPrivate *self) {
  delete self;
}

//  bool QPlaceSearchResultPrivate::compare(const QPlaceSearchResultPrivate
//      *other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK25QPlaceSearchResultPrivate7compareEPKS_(
    const QPlaceSearchResultPrivate *self,
    const QPlaceSearchResultPrivate *other) {
  return self->compare(other);
}

//  const QSharedDataPointer<QPlaceSearchResultPrivate>
//      &QPlaceSearchResultPrivate::extract_d(const QPlaceSearchResult
//      &other)
extern "C" Q_DECL_EXPORT
const QSharedDataPointer<QPlaceSearchResultPrivate> *ritual_ZN25QPlaceSearchResultPrivate9extract_dERK18QPlaceSearchResult(
    const QPlaceSearchResult *other) {
  return &(QPlaceSearchResultPrivate::extract_d(*other));
}

//  QPlaceSearchResultPrivate *QPlaceSearchResultPrivate::clone() const
extern "C" Q_DECL_EXPORT
QPlaceSearchResultPrivate *ritual_ZNK25QPlaceSearchResultPrivate5cloneEv(
    const QPlaceSearchResultPrivate *self) {
  return self->clone();
}

//  QPlaceSearchResult::SearchResultType QPlaceSearchResultPrivate::type()
//      const
extern "C" Q_DECL_EXPORT
QPlaceSearchResult::SearchResultType ritual_ZNK25QPlaceSearchResultPrivate4typeEv(
    const QPlaceSearchResultPrivate *self) {
  return self->type();
}

//  void QPlaceSearchResultPrivate::copyIfPossible(QSharedDataPointer<QPlaceS
//      earchResultPrivate> &d_ptr, const QPlaceSearchResult &other)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QPlaceSearchResultPrivate14copyIfPossibleER18QSharedDataPointerIS_ERK18QPlaceSearchResult(
    QSharedDataPointer<QPlaceSearchResultPrivate> *d_ptr,
    const QPlaceSearchResult *other) {
  QPlaceSearchResultPrivate::copyIfPossible(*d_ptr, *other);
}

//  a Python function taken by a CuteQPlaceSearchResultPrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QPlaceSearchResultPrivate(
    QPlaceSearchResultPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQPlaceSearchResultPrivate *>(self)->take(key, call);
}

//  bool QPlaceSearchResultPrivate::compare(const QPlaceSearchResultPrivate
//      *other) const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK25QPlaceSearchResultPrivate7compareEPKS_(
    const QPlaceSearchResultPrivate *self,
    const QPlaceSearchResultPrivate *other) {
  return self->QPlaceSearchResultPrivate::compare(other);
}

//  QPlaceSearchResultPrivate *QPlaceSearchResultPrivate::clone() const
extern "C" Q_DECL_EXPORT
QPlaceSearchResultPrivate *ritual_own_ZNK25QPlaceSearchResultPrivate5cloneEv(
    const QPlaceSearchResultPrivate *self) {
  return self->QPlaceSearchResultPrivate::clone();
}

//  QPlaceSearchResult::SearchResultType QPlaceSearchResultPrivate::type()
//      const
extern "C" Q_DECL_EXPORT
QPlaceSearchResult::SearchResultType ritual_own_ZNK25QPlaceSearchResultPrivate4typeEv(
    const QPlaceSearchResultPrivate *self) {
  return self->QPlaceSearchResultPrivate::type();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>
#include <QtLocation/qplaceicon.h>

//  QPlaceSearchResultPrivate::QPlaceSearchResultPrivate(const
//      QPlaceSearchResultPrivate &other)
extern "C" Q_DECL_EXPORT
QPlaceSearchResultPrivate *ritual_ZN25QPlaceSearchResultPrivateC1ERKS_(
    const QPlaceSearchResultPrivate *other) {
  return new CuteQPlaceSearchResultPrivate(*other);
}

//  reads the data member QString QPlaceSearchResultPrivate::title
extern "C" Q_DECL_EXPORT
QString *ritual_get_25QPlaceSearchResultPrivate5title(
    QPlaceSearchResultPrivate *self) {
  return new QString(self->title);
}

//  writes the data member QString QPlaceSearchResultPrivate::title
extern "C" Q_DECL_EXPORT
void ritual_set_25QPlaceSearchResultPrivate5title(
    QPlaceSearchResultPrivate *self,
    const QString *value) {
  self->title = *value;
}

//  reads the data member QPlaceIcon QPlaceSearchResultPrivate::icon
extern "C" Q_DECL_EXPORT
QPlaceIcon *ritual_get_25QPlaceSearchResultPrivate4icon(
    QPlaceSearchResultPrivate *self) {
  return &self->icon;
}

//  writes the data member QPlaceIcon QPlaceSearchResultPrivate::icon
extern "C" Q_DECL_EXPORT
void ritual_set_25QPlaceSearchResultPrivate4icon(
    QPlaceSearchResultPrivate *self,
    const QPlaceIcon *value) {
  self->icon = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QPlaceSearchResultPrivate, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QPlaceSearchResultPrivate() {
  return new QMetaType(QMetaType::fromType<QPlaceSearchResultPrivate>());
}
