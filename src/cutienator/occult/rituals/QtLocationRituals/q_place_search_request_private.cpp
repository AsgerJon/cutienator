//  Written by dev_tooling.RitualGenerator from the records of
//  QtLocation/6.12.0/QtLocation/private/qplacesearchrequest_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtLocation/private/qlocationglobal_p.h>
#include <QtLocation/QtLocation>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLocation/private/qplacesearchrequest_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLocation/qplacesearchrequest.h>

//  bool QPlaceSearchRequestPrivate::operator==(const
//      QPlaceSearchRequestPrivate &other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK26QPlaceSearchRequestPrivateeqERKS_(
    const QPlaceSearchRequestPrivate *self,
    const QPlaceSearchRequestPrivate *other) {
  return self->operator==(*other);
}

//  void QPlaceSearchRequestPrivate::clear()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QPlaceSearchRequestPrivate5clearEv(
    QPlaceSearchRequestPrivate *self) {
  self->clear();
}

//  const QPlaceSearchRequestPrivate *QPlaceSearchRequestPrivate::get(const
//      QPlaceSearchRequest &request)
extern "C" Q_DECL_EXPORT
const QPlaceSearchRequestPrivate *ritual_ZN26QPlaceSearchRequestPrivate3getERK19QPlaceSearchRequest(
    const QPlaceSearchRequest *request) {
  return QPlaceSearchRequestPrivate::get(*request);
}

//  QPlaceSearchRequestPrivate
//      *QPlaceSearchRequestPrivate::get(QPlaceSearchRequest &request)
extern "C" Q_DECL_EXPORT
QPlaceSearchRequestPrivate *ritual_ZN26QPlaceSearchRequestPrivate3getER19QPlaceSearchRequest(
    QPlaceSearchRequest *request) {
  return QPlaceSearchRequestPrivate::get(*request);
}

//  QPlaceSearchRequestPrivate::~QPlaceSearchRequestPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QPlaceSearchRequestPrivateD1Ev(
    QPlaceSearchRequestPrivate *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>
#include <QtLocation/qplacecategory.h>
#include <QtPositioning/qgeoshape.h>
#include <QtLocation/qgeoroute.h>
#include <QtCore/qvariant.h>
#include <QtCore/qlist.h>

//  QPlaceSearchRequestPrivate::QPlaceSearchRequestPrivate()
extern "C" Q_DECL_EXPORT
QPlaceSearchRequestPrivate *ritual_ZN26QPlaceSearchRequestPrivateC1Ev() {
  return new QPlaceSearchRequestPrivate();
}

//  QPlaceSearchRequestPrivate::QPlaceSearchRequestPrivate(const
//      QPlaceSearchRequestPrivate &other)
extern "C" Q_DECL_EXPORT
QPlaceSearchRequestPrivate *ritual_ZN26QPlaceSearchRequestPrivateC1ERKS_(
    const QPlaceSearchRequestPrivate *other) {
  return new QPlaceSearchRequestPrivate(*other);
}

//  reads the data member QString QPlaceSearchRequestPrivate::searchTerm
extern "C" Q_DECL_EXPORT
QString *ritual_get_26QPlaceSearchRequestPrivate10searchTerm(
    QPlaceSearchRequestPrivate *self) {
  return new QString(self->searchTerm);
}

//  writes the data member QString QPlaceSearchRequestPrivate::searchTerm
extern "C" Q_DECL_EXPORT
void ritual_set_26QPlaceSearchRequestPrivate10searchTerm(
    QPlaceSearchRequestPrivate *self,
    const QString *value) {
  self->searchTerm = *value;
}

//  reads the data member QList<QPlaceCategory>
//      QPlaceSearchRequestPrivate::categories
extern "C" Q_DECL_EXPORT
QList<QPlaceCategory> *ritual_get_26QPlaceSearchRequestPrivate10categories(
    QPlaceSearchRequestPrivate *self) {
  return &self->categories;
}

//  writes the data member QList<QPlaceCategory>
//      QPlaceSearchRequestPrivate::categories
extern "C" Q_DECL_EXPORT
void ritual_set_26QPlaceSearchRequestPrivate10categories(
    QPlaceSearchRequestPrivate *self,
    const QList<QPlaceCategory> *value) {
  self->categories = *value;
}

//  reads the data member QGeoShape QPlaceSearchRequestPrivate::searchArea
extern "C" Q_DECL_EXPORT
QGeoShape *ritual_get_26QPlaceSearchRequestPrivate10searchArea(
    QPlaceSearchRequestPrivate *self) {
  return &self->searchArea;
}

//  writes the data member QGeoShape QPlaceSearchRequestPrivate::searchArea
extern "C" Q_DECL_EXPORT
void ritual_set_26QPlaceSearchRequestPrivate10searchArea(
    QPlaceSearchRequestPrivate *self,
    const QGeoShape *value) {
  self->searchArea = *value;
}

//  reads the data member QString
//      QPlaceSearchRequestPrivate::recommendationId
extern "C" Q_DECL_EXPORT
QString *ritual_get_26QPlaceSearchRequestPrivate16recommendationId(
    QPlaceSearchRequestPrivate *self) {
  return new QString(self->recommendationId);
}

//  writes the data member QString
//      QPlaceSearchRequestPrivate::recommendationId
extern "C" Q_DECL_EXPORT
void ritual_set_26QPlaceSearchRequestPrivate16recommendationId(
    QPlaceSearchRequestPrivate *self,
    const QString *value) {
  self->recommendationId = *value;
}

//  reads the data member QLocation::VisibilityScope
//      QPlaceSearchRequestPrivate::visibilityScope
extern "C" Q_DECL_EXPORT
int ritual_get_26QPlaceSearchRequestPrivate15visibilityScope(
    QPlaceSearchRequestPrivate *self) {
  return static_cast<int>(self->visibilityScope.toInt());
}

//  writes the data member QLocation::VisibilityScope
//      QPlaceSearchRequestPrivate::visibilityScope
extern "C" Q_DECL_EXPORT
void ritual_set_26QPlaceSearchRequestPrivate15visibilityScope(
    QPlaceSearchRequestPrivate *self,
    int value) {
  self->visibilityScope = QFlags<QLocation::Visibility>::fromInt(value);
}

//  reads the data member QPlaceSearchRequest::RelevanceHint
//      QPlaceSearchRequestPrivate::relevanceHint
extern "C" Q_DECL_EXPORT
QPlaceSearchRequest::RelevanceHint ritual_get_26QPlaceSearchRequestPrivate13relevanceHint(
    QPlaceSearchRequestPrivate *self) {
  return self->relevanceHint;
}

//  writes the data member QPlaceSearchRequest::RelevanceHint
//      QPlaceSearchRequestPrivate::relevanceHint
extern "C" Q_DECL_EXPORT
void ritual_set_26QPlaceSearchRequestPrivate13relevanceHint(
    QPlaceSearchRequestPrivate *self,
    QPlaceSearchRequest::RelevanceHint value) {
  self->relevanceHint = value;
}

//  reads the data member QGeoRoute
//      QPlaceSearchRequestPrivate::routeSearchArea
extern "C" Q_DECL_EXPORT
QGeoRoute *ritual_get_26QPlaceSearchRequestPrivate15routeSearchArea(
    QPlaceSearchRequestPrivate *self) {
  return &self->routeSearchArea;
}

//  writes the data member QGeoRoute
//      QPlaceSearchRequestPrivate::routeSearchArea
extern "C" Q_DECL_EXPORT
void ritual_set_26QPlaceSearchRequestPrivate15routeSearchArea(
    QPlaceSearchRequestPrivate *self,
    const QGeoRoute *value) {
  self->routeSearchArea = *value;
}

//  reads the data member int QPlaceSearchRequestPrivate::limit
extern "C" Q_DECL_EXPORT
int ritual_get_26QPlaceSearchRequestPrivate5limit(
    QPlaceSearchRequestPrivate *self) {
  return self->limit;
}

//  writes the data member int QPlaceSearchRequestPrivate::limit
extern "C" Q_DECL_EXPORT
void ritual_set_26QPlaceSearchRequestPrivate5limit(
    QPlaceSearchRequestPrivate *self,
    int value) {
  self->limit = value;
}

//  reads the data member QVariant QPlaceSearchRequestPrivate::searchContext
extern "C" Q_DECL_EXPORT
QVariant *ritual_get_26QPlaceSearchRequestPrivate13searchContext(
    QPlaceSearchRequestPrivate *self) {
  return &self->searchContext;
}

//  writes the data member QVariant QPlaceSearchRequestPrivate::searchContext
extern "C" Q_DECL_EXPORT
void ritual_set_26QPlaceSearchRequestPrivate13searchContext(
    QPlaceSearchRequestPrivate *self,
    const QVariant *value) {
  self->searchContext = *value;
}

//  reads the data member bool QPlaceSearchRequestPrivate::related
extern "C" Q_DECL_EXPORT
bool ritual_get_26QPlaceSearchRequestPrivate7related(
    QPlaceSearchRequestPrivate *self) {
  return self->related;
}

//  writes the data member bool QPlaceSearchRequestPrivate::related
extern "C" Q_DECL_EXPORT
void ritual_set_26QPlaceSearchRequestPrivate7related(
    QPlaceSearchRequestPrivate *self,
    bool value) {
  self->related = value;
}

//  reads the data member int QPlaceSearchRequestPrivate::page
extern "C" Q_DECL_EXPORT
int ritual_get_26QPlaceSearchRequestPrivate4page(
    QPlaceSearchRequestPrivate *self) {
  return self->page;
}

//  writes the data member int QPlaceSearchRequestPrivate::page
extern "C" Q_DECL_EXPORT
void ritual_set_26QPlaceSearchRequestPrivate4page(
    QPlaceSearchRequestPrivate *self,
    int value) {
  self->page = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QPlaceSearchRequestPrivate, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QPlaceSearchRequestPrivate() {
  return new QMetaType(QMetaType::fromType<QPlaceSearchRequestPrivate>());
}
