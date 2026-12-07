//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlXmlListModel/6.12.0/QtQmlXmlListModel/private/qqmlxmllistmodel_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtQmlXmlListModel/private/qtqmlxmllistmodelglobal_p.h>
#include <QtQmlXmlListModel/QtQmlXmlListModel>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlXmlListModel/private/qqmlxmllistmodel_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQmlXmlListModelQueryJob::~QQmlXmlListModelQueryJob()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QQmlXmlListModelQueryJobD1Ev(
    QQmlXmlListModelQueryJob *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qbytearray.h>
#include <QtCore/qstring.h>
#include <QtCore/qlist.h>

//  QQmlXmlListModelQueryJob::QQmlXmlListModelQueryJob()
extern "C" Q_DECL_EXPORT
QQmlXmlListModelQueryJob *ritual_ZN24QQmlXmlListModelQueryJobC1Ev() {
  return new QQmlXmlListModelQueryJob();
}

//  QQmlXmlListModelQueryJob::QQmlXmlListModelQueryJob(const
//      QQmlXmlListModelQueryJob &other)
extern "C" Q_DECL_EXPORT
QQmlXmlListModelQueryJob *ritual_ZN24QQmlXmlListModelQueryJobC1ERKS_(
    const QQmlXmlListModelQueryJob *other) {
  return new QQmlXmlListModelQueryJob(*other);
}

//  reads the data member int QQmlXmlListModelQueryJob::queryId
extern "C" Q_DECL_EXPORT
int ritual_get_24QQmlXmlListModelQueryJob7queryId(
    QQmlXmlListModelQueryJob *self) {
  return self->queryId;
}

//  writes the data member int QQmlXmlListModelQueryJob::queryId
extern "C" Q_DECL_EXPORT
void ritual_set_24QQmlXmlListModelQueryJob7queryId(
    QQmlXmlListModelQueryJob *self,
    int value) {
  self->queryId = value;
}

//  reads the data member QByteArray QQmlXmlListModelQueryJob::data
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_24QQmlXmlListModelQueryJob4data(
    QQmlXmlListModelQueryJob *self) {
  return &self->data;
}

//  writes the data member QByteArray QQmlXmlListModelQueryJob::data
extern "C" Q_DECL_EXPORT
void ritual_set_24QQmlXmlListModelQueryJob4data(
    QQmlXmlListModelQueryJob *self,
    const QByteArray *value) {
  self->data = *value;
}

//  reads the data member QString QQmlXmlListModelQueryJob::query
extern "C" Q_DECL_EXPORT
QString *ritual_get_24QQmlXmlListModelQueryJob5query(
    QQmlXmlListModelQueryJob *self) {
  return new QString(self->query);
}

//  writes the data member QString QQmlXmlListModelQueryJob::query
extern "C" Q_DECL_EXPORT
void ritual_set_24QQmlXmlListModelQueryJob5query(
    QQmlXmlListModelQueryJob *self,
    const QString *value) {
  self->query = *value;
}

//  reads the data member QStringList QQmlXmlListModelQueryJob::roleNames
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_24QQmlXmlListModelQueryJob9roleNames(
    QQmlXmlListModelQueryJob *self) {
  return &self->roleNames;
}

//  writes the data member QStringList QQmlXmlListModelQueryJob::roleNames
extern "C" Q_DECL_EXPORT
void ritual_set_24QQmlXmlListModelQueryJob9roleNames(
    QQmlXmlListModelQueryJob *self,
    const QList<QString> *value) {
  self->roleNames = *value;
}

//  reads the data member QStringList QQmlXmlListModelQueryJob::elementNames
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_24QQmlXmlListModelQueryJob12elementNames(
    QQmlXmlListModelQueryJob *self) {
  return &self->elementNames;
}

//  writes the data member QStringList QQmlXmlListModelQueryJob::elementNames
extern "C" Q_DECL_EXPORT
void ritual_set_24QQmlXmlListModelQueryJob12elementNames(
    QQmlXmlListModelQueryJob *self,
    const QList<QString> *value) {
  self->elementNames = *value;
}

//  reads the data member QStringList
//      QQmlXmlListModelQueryJob::elementAttributes
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_24QQmlXmlListModelQueryJob17elementAttributes(
    QQmlXmlListModelQueryJob *self) {
  return &self->elementAttributes;
}

//  writes the data member QStringList
//      QQmlXmlListModelQueryJob::elementAttributes
extern "C" Q_DECL_EXPORT
void ritual_set_24QQmlXmlListModelQueryJob17elementAttributes(
    QQmlXmlListModelQueryJob *self,
    const QList<QString> *value) {
  self->elementAttributes = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlXmlListModelQueryJob, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlXmlListModelQueryJob() {
  return new QMetaType(QMetaType::fromType<QQmlXmlListModelQueryJob>());
}
