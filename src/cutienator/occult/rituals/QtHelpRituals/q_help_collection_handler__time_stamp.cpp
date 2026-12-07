//  Written by dev_tooling.RitualGenerator from the records of
//  QtHelp/6.12.0/QtHelp/private/qhelpcollectionhandler_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtHelp/QtHelp>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtHelp/private/qhelpcollectionhandler_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QHelpCollectionHandler::TimeStamp::~TimeStamp()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QHelpCollectionHandler9TimeStampD1Ev(
    QHelpCollectionHandler::TimeStamp *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>
#include <QtCore/qdatetime.h>

//  QHelpCollectionHandler::TimeStamp::TimeStamp()
extern "C" Q_DECL_EXPORT
QHelpCollectionHandler::TimeStamp *ritual_ZN22QHelpCollectionHandler9TimeStampC1Ev() {
  return new QHelpCollectionHandler::TimeStamp();
}

//  QHelpCollectionHandler::TimeStamp::TimeStamp(const
//      QHelpCollectionHandler::TimeStamp &other)
extern "C" Q_DECL_EXPORT
QHelpCollectionHandler::TimeStamp *ritual_ZN22QHelpCollectionHandler9TimeStampC1ERKS0_(
    const QHelpCollectionHandler::TimeStamp *other) {
  return new QHelpCollectionHandler::TimeStamp(*other);
}

//  reads the data member int QHelpCollectionHandler::TimeStamp::namespaceId
extern "C" Q_DECL_EXPORT
int ritual_get_22QHelpCollectionHandler9TimeStamp11namespaceId(
    QHelpCollectionHandler::TimeStamp *self) {
  return self->namespaceId;
}

//  writes the data member int QHelpCollectionHandler::TimeStamp::namespaceId
extern "C" Q_DECL_EXPORT
void ritual_set_22QHelpCollectionHandler9TimeStamp11namespaceId(
    QHelpCollectionHandler::TimeStamp *self,
    int value) {
  self->namespaceId = value;
}

//  reads the data member int QHelpCollectionHandler::TimeStamp::folderId
extern "C" Q_DECL_EXPORT
int ritual_get_22QHelpCollectionHandler9TimeStamp8folderId(
    QHelpCollectionHandler::TimeStamp *self) {
  return self->folderId;
}

//  writes the data member int QHelpCollectionHandler::TimeStamp::folderId
extern "C" Q_DECL_EXPORT
void ritual_set_22QHelpCollectionHandler9TimeStamp8folderId(
    QHelpCollectionHandler::TimeStamp *self,
    int value) {
  self->folderId = value;
}

//  reads the data member QString QHelpCollectionHandler::TimeStamp::fileName
extern "C" Q_DECL_EXPORT
QString *ritual_get_22QHelpCollectionHandler9TimeStamp8fileName(
    QHelpCollectionHandler::TimeStamp *self) {
  return new QString(self->fileName);
}

//  writes the data member QString
//      QHelpCollectionHandler::TimeStamp::fileName
extern "C" Q_DECL_EXPORT
void ritual_set_22QHelpCollectionHandler9TimeStamp8fileName(
    QHelpCollectionHandler::TimeStamp *self,
    const QString *value) {
  self->fileName = *value;
}

//  reads the data member int QHelpCollectionHandler::TimeStamp::size
extern "C" Q_DECL_EXPORT
int ritual_get_22QHelpCollectionHandler9TimeStamp4size(
    QHelpCollectionHandler::TimeStamp *self) {
  return self->size;
}

//  writes the data member int QHelpCollectionHandler::TimeStamp::size
extern "C" Q_DECL_EXPORT
void ritual_set_22QHelpCollectionHandler9TimeStamp4size(
    QHelpCollectionHandler::TimeStamp *self,
    int value) {
  self->size = value;
}

//  reads the data member QDateTime
//      QHelpCollectionHandler::TimeStamp::timeStamp
extern "C" Q_DECL_EXPORT
QDateTime *ritual_get_22QHelpCollectionHandler9TimeStamp9timeStamp(
    QHelpCollectionHandler::TimeStamp *self) {
  return &self->timeStamp;
}

//  writes the data member QDateTime
//      QHelpCollectionHandler::TimeStamp::timeStamp
extern "C" Q_DECL_EXPORT
void ritual_set_22QHelpCollectionHandler9TimeStamp9timeStamp(
    QHelpCollectionHandler::TimeStamp *self,
    const QDateTime *value) {
  self->timeStamp = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QHelpCollectionHandler::TimeStamp, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QHelpCollectionHandler_TimeStamp() {
  return new QMetaType(QMetaType::fromType<QHelpCollectionHandler::TimeStamp>());
}
