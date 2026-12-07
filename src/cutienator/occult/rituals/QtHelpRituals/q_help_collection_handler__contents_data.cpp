//  Written by dev_tooling.RitualGenerator from the records of
//  QtHelp/6.12.0/QtHelp/private/qhelpcollectionhandler_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtHelp/QtHelp>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtHelp/private/qhelpcollectionhandler_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QHelpCollectionHandler::ContentsData::~ContentsData()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QHelpCollectionHandler12ContentsDataD1Ev(
    QHelpCollectionHandler::ContentsData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qlist.h>

//  QHelpCollectionHandler::ContentsData::ContentsData()
extern "C" Q_DECL_EXPORT
QHelpCollectionHandler::ContentsData *ritual_ZN22QHelpCollectionHandler12ContentsDataC1Ev() {
  return new QHelpCollectionHandler::ContentsData();
}

//  QHelpCollectionHandler::ContentsData::ContentsData(const
//      QHelpCollectionHandler::ContentsData &other)
extern "C" Q_DECL_EXPORT
QHelpCollectionHandler::ContentsData *ritual_ZN22QHelpCollectionHandler12ContentsDataC1ERKS0_(
    const QHelpCollectionHandler::ContentsData *other) {
  return new QHelpCollectionHandler::ContentsData(*other);
}

//  reads the data member QString
//      QHelpCollectionHandler::ContentsData::namespaceName
extern "C" Q_DECL_EXPORT
QString *ritual_get_22QHelpCollectionHandler12ContentsData13namespaceName(
    QHelpCollectionHandler::ContentsData *self) {
  return new QString(self->namespaceName);
}

//  writes the data member QString
//      QHelpCollectionHandler::ContentsData::namespaceName
extern "C" Q_DECL_EXPORT
void ritual_set_22QHelpCollectionHandler12ContentsData13namespaceName(
    QHelpCollectionHandler::ContentsData *self,
    const QString *value) {
  self->namespaceName = *value;
}

//  reads the data member QString
//      QHelpCollectionHandler::ContentsData::folderName
extern "C" Q_DECL_EXPORT
QString *ritual_get_22QHelpCollectionHandler12ContentsData10folderName(
    QHelpCollectionHandler::ContentsData *self) {
  return new QString(self->folderName);
}

//  writes the data member QString
//      QHelpCollectionHandler::ContentsData::folderName
extern "C" Q_DECL_EXPORT
void ritual_set_22QHelpCollectionHandler12ContentsData10folderName(
    QHelpCollectionHandler::ContentsData *self,
    const QString *value) {
  self->folderName = *value;
}

//  reads the data member QList<QByteArray>
//      QHelpCollectionHandler::ContentsData::contentsList
extern "C" Q_DECL_EXPORT
QList<QByteArray> *ritual_get_22QHelpCollectionHandler12ContentsData12contentsList(
    QHelpCollectionHandler::ContentsData *self) {
  return &self->contentsList;
}

//  writes the data member QList<QByteArray>
//      QHelpCollectionHandler::ContentsData::contentsList
extern "C" Q_DECL_EXPORT
void ritual_set_22QHelpCollectionHandler12ContentsData12contentsList(
    QHelpCollectionHandler::ContentsData *self,
    const QList<QByteArray> *value) {
  self->contentsList = *value;
}

//  QList<QHelpCollectionHandler::ContentsData>::QList()
extern "C" Q_DECL_EXPORT
QList<QHelpCollectionHandler::ContentsData> *ritual_list_make_QHelpCollectionHandler__ContentsData() {
  return new QList<QHelpCollectionHandler::ContentsData>();
}

//  void QList<QHelpCollectionHandler::ContentsData>::append(const
//      QHelpCollectionHandler::ContentsData &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QHelpCollectionHandler__ContentsData(
    QList<QHelpCollectionHandler::ContentsData> *self,
    const QHelpCollectionHandler::ContentsData *element) {
  self->append(*element);
}

//  qsizetype QList<QHelpCollectionHandler::ContentsData>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QHelpCollectionHandler__ContentsData(
    const QList<QHelpCollectionHandler::ContentsData> *self) {
  return self->size();
}

//  const QHelpCollectionHandler::ContentsData
//      &QList<QHelpCollectionHandler::ContentsData>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QHelpCollectionHandler::ContentsData *ritual_list_at_QHelpCollectionHandler__ContentsData(
    const QList<QHelpCollectionHandler::ContentsData> *self,
    long long index) {
  return new QHelpCollectionHandler::ContentsData(self->at(index));
}

//  QList<QHelpCollectionHandler::ContentsData>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QHelpCollectionHandler__ContentsData(
    QList<QHelpCollectionHandler::ContentsData> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QHelpCollectionHandler::ContentsData, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QHelpCollectionHandler_ContentsData() {
  return new QMetaType(QMetaType::fromType<QHelpCollectionHandler::ContentsData>());
}

//  the QMetaType of QList<QHelpCollectionHandler::ContentsData>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QHelpCollectionHandler__ContentsData() {
  return new QMetaType(QMetaType::fromType<QList<QHelpCollectionHandler::ContentsData>>());
}

//  the QMetaSequence of QList<QHelpCollectionHandler::ContentsData>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QHelpCollectionHandler__ContentsData() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QHelpCollectionHandler::ContentsData>>());
}
