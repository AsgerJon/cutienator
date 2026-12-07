//  Written by dev_tooling.RitualGenerator from the records of
//  QtPdf/6.12.0/QtPdf/private/qpdflinkmodel_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtPdf/private/qtpdfglobal_p.h>
#include <QtPdf/qpdflinkmodel.h>
#include <QtPdf/QtPdf>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtPdf/private/qpdflinkmodel_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QPdfLinkModel *QPdfLinkModelPrivate::q_func()
extern "C" Q_DECL_EXPORT
QPdfLinkModel *ritual_ZN20QPdfLinkModelPrivate6q_funcEv(
    QPdfLinkModelPrivate *self) {
  return self->q_func();
}

//  const QPdfLinkModel *QPdfLinkModelPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QPdfLinkModel *ritual_ZNK20QPdfLinkModelPrivate6q_funcEv(
    const QPdfLinkModelPrivate *self) {
  return self->q_func();
}

//  QPdfLinkModelPrivate::QPdfLinkModelPrivate(QPdfLinkModel *qq)
extern "C" Q_DECL_EXPORT
QPdfLinkModelPrivate *ritual_ZN20QPdfLinkModelPrivateC1EP13QPdfLinkModel(
    QPdfLinkModel *qq) {
  return new QPdfLinkModelPrivate(qq);
}

//  QPdfLinkModelPrivate::~QPdfLinkModelPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QPdfLinkModelPrivateD1Ev(QPdfLinkModelPrivate *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qbytearray.h>
#include <QtPdf/qpdflink.h>
#include <QtCore/qlist.h>
#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

//  QPdfLinkModelPrivate::QPdfLinkModelPrivate(const QPdfLinkModelPrivate
//      &other)
extern "C" Q_DECL_EXPORT
QPdfLinkModelPrivate *ritual_ZN20QPdfLinkModelPrivateC1ERKS_(
    const QPdfLinkModelPrivate *other) {
  return new QPdfLinkModelPrivate(*other);
}

//  reads the data member QPdfLinkModel * QPdfLinkModelPrivate::q_ptr
extern "C" Q_DECL_EXPORT
QPdfLinkModel *ritual_get_20QPdfLinkModelPrivate5q_ptr(
    QPdfLinkModelPrivate *self) {
  return self->q_ptr;
}

//  writes the data member QPdfLinkModel * QPdfLinkModelPrivate::q_ptr
extern "C" Q_DECL_EXPORT
void ritual_set_20QPdfLinkModelPrivate5q_ptr(
    QPdfLinkModelPrivate *self,
    QPdfLinkModel *value) {
  self->q_ptr = value;
}

//  reads the data member QHash<int, QByteArray>
//      QPdfLinkModelPrivate::roleNames
extern "C" Q_DECL_EXPORT
QHash<int, QByteArray> *ritual_get_20QPdfLinkModelPrivate9roleNames(
    QPdfLinkModelPrivate *self) {
  return &self->roleNames;
}

//  writes the data member QHash<int, QByteArray>
//      QPdfLinkModelPrivate::roleNames
extern "C" Q_DECL_EXPORT
void ritual_set_20QPdfLinkModelPrivate9roleNames(
    QPdfLinkModelPrivate *self,
    const QHash<int, QByteArray> *value) {
  self->roleNames = *value;
}

//  reads the data member QPdfDocument * QPdfLinkModelPrivate::document
extern "C" Q_DECL_EXPORT
QPdfDocument *ritual_get_20QPdfLinkModelPrivate8document(
    QPdfLinkModelPrivate *self) {
  return self->document;
}

//  writes the data member QPdfDocument * QPdfLinkModelPrivate::document
extern "C" Q_DECL_EXPORT
void ritual_set_20QPdfLinkModelPrivate8document(
    QPdfLinkModelPrivate *self,
    QPdfDocument *value) {
  self->document = value;
}

//  reads the data member QList<QPdfLink> QPdfLinkModelPrivate::links
extern "C" Q_DECL_EXPORT
QList<QPdfLink> *ritual_get_20QPdfLinkModelPrivate5links(
    QPdfLinkModelPrivate *self) {
  return &self->links;
}

//  writes the data member QList<QPdfLink> QPdfLinkModelPrivate::links
extern "C" Q_DECL_EXPORT
void ritual_set_20QPdfLinkModelPrivate5links(
    QPdfLinkModelPrivate *self,
    const QList<QPdfLink> *value) {
  self->links = *value;
}

//  reads the data member int QPdfLinkModelPrivate::page
extern "C" Q_DECL_EXPORT
int ritual_get_20QPdfLinkModelPrivate4page(QPdfLinkModelPrivate *self) {
  return self->page;
}

//  writes the data member int QPdfLinkModelPrivate::page
extern "C" Q_DECL_EXPORT
void ritual_set_20QPdfLinkModelPrivate4page(
    QPdfLinkModelPrivate *self,
    int value) {
  self->page = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QPdfLinkModelPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QPdfLinkModelPrivate() {
  return new QMetaType(QMetaType::fromType<QPdfLinkModelPrivate>());
}
