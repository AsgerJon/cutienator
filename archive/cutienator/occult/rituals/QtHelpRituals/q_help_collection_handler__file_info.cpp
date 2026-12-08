//  Written by dev_tooling.RitualGenerator from the records of
//  QtHelp/6.12.0/QtHelp/private/qhelpcollectionhandler_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtHelp/QtHelp>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtHelp/private/qhelpcollectionhandler_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QHelpCollectionHandler::FileInfo::~FileInfo()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QHelpCollectionHandler8FileInfoD1Ev(
    QHelpCollectionHandler::FileInfo *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>

//  QHelpCollectionHandler::FileInfo::FileInfo()
extern "C" Q_DECL_EXPORT
QHelpCollectionHandler::FileInfo *ritual_ZN22QHelpCollectionHandler8FileInfoC1Ev() {
  return new QHelpCollectionHandler::FileInfo();
}

//  QHelpCollectionHandler::FileInfo::FileInfo(const
//      QHelpCollectionHandler::FileInfo &other)
extern "C" Q_DECL_EXPORT
QHelpCollectionHandler::FileInfo *ritual_ZN22QHelpCollectionHandler8FileInfoC1ERKS0_(
    const QHelpCollectionHandler::FileInfo *other) {
  return new QHelpCollectionHandler::FileInfo(*other);
}

//  reads the data member QString QHelpCollectionHandler::FileInfo::fileName
extern "C" Q_DECL_EXPORT
QString *ritual_get_22QHelpCollectionHandler8FileInfo8fileName(
    QHelpCollectionHandler::FileInfo *self) {
  return new QString(self->fileName);
}

//  writes the data member QString QHelpCollectionHandler::FileInfo::fileName
extern "C" Q_DECL_EXPORT
void ritual_set_22QHelpCollectionHandler8FileInfo8fileName(
    QHelpCollectionHandler::FileInfo *self,
    const QString *value) {
  self->fileName = *value;
}

//  reads the data member QString
//      QHelpCollectionHandler::FileInfo::folderName
extern "C" Q_DECL_EXPORT
QString *ritual_get_22QHelpCollectionHandler8FileInfo10folderName(
    QHelpCollectionHandler::FileInfo *self) {
  return new QString(self->folderName);
}

//  writes the data member QString
//      QHelpCollectionHandler::FileInfo::folderName
extern "C" Q_DECL_EXPORT
void ritual_set_22QHelpCollectionHandler8FileInfo10folderName(
    QHelpCollectionHandler::FileInfo *self,
    const QString *value) {
  self->folderName = *value;
}

//  reads the data member QString
//      QHelpCollectionHandler::FileInfo::namespaceName
extern "C" Q_DECL_EXPORT
QString *ritual_get_22QHelpCollectionHandler8FileInfo13namespaceName(
    QHelpCollectionHandler::FileInfo *self) {
  return new QString(self->namespaceName);
}

//  writes the data member QString
//      QHelpCollectionHandler::FileInfo::namespaceName
extern "C" Q_DECL_EXPORT
void ritual_set_22QHelpCollectionHandler8FileInfo13namespaceName(
    QHelpCollectionHandler::FileInfo *self,
    const QString *value) {
  self->namespaceName = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QHelpCollectionHandler::FileInfo, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QHelpCollectionHandler_FileInfo() {
  return new QMetaType(QMetaType::fromType<QHelpCollectionHandler::FileInfo>());
}
