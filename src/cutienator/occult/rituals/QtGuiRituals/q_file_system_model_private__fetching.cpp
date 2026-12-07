//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qfilesystemmodel_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtGui/private/qtguiglobal_p.h>
#if QT_CONFIG(filesystemmodel)
#if QT_CONFIG(filesystemmodel)
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qfilesystemmodel_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QFileSystemModelPrivate::Fetching::~Fetching()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QFileSystemModelPrivate8FetchingD1Ev(
    QFileSystemModelPrivate::Fetching *self) {
  delete self;
}

#endif  // QT_CONFIG(filesystemmodel)
#endif  // QT_CONFIG(filesystemmodel)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(filesystemmodel)
#if QT_CONFIG(filesystemmodel)
#include <QtCore/qstring.h>
#include <QtCore/qlist.h>

//  QFileSystemModelPrivate::Fetching::Fetching()
extern "C" Q_DECL_EXPORT
QFileSystemModelPrivate::Fetching *ritual_ZN23QFileSystemModelPrivate8FetchingC1Ev() {
  return new QFileSystemModelPrivate::Fetching();
}

//  QFileSystemModelPrivate::Fetching::Fetching(const
//      QFileSystemModelPrivate::Fetching &other)
extern "C" Q_DECL_EXPORT
QFileSystemModelPrivate::Fetching *ritual_ZN23QFileSystemModelPrivate8FetchingC1ERKS0_(
    const QFileSystemModelPrivate::Fetching *other) {
  return new QFileSystemModelPrivate::Fetching(*other);
}

//  reads the data member QString QFileSystemModelPrivate::Fetching::dir
extern "C" Q_DECL_EXPORT
QString *ritual_get_23QFileSystemModelPrivate8Fetching3dir(
    QFileSystemModelPrivate::Fetching *self) {
  return new QString(self->dir);
}

//  writes the data member QString QFileSystemModelPrivate::Fetching::dir
extern "C" Q_DECL_EXPORT
void ritual_set_23QFileSystemModelPrivate8Fetching3dir(
    QFileSystemModelPrivate::Fetching *self,
    const QString *value) {
  self->dir = *value;
}

//  reads the data member QString QFileSystemModelPrivate::Fetching::file
extern "C" Q_DECL_EXPORT
QString *ritual_get_23QFileSystemModelPrivate8Fetching4file(
    QFileSystemModelPrivate::Fetching *self) {
  return new QString(self->file);
}

//  writes the data member QString QFileSystemModelPrivate::Fetching::file
extern "C" Q_DECL_EXPORT
void ritual_set_23QFileSystemModelPrivate8Fetching4file(
    QFileSystemModelPrivate::Fetching *self,
    const QString *value) {
  self->file = *value;
}

//  reads the data member const QFileSystemNode *
//      QFileSystemModelPrivate::Fetching::node
extern "C" Q_DECL_EXPORT
const QFileSystemModelPrivate::QFileSystemNode *ritual_get_23QFileSystemModelPrivate8Fetching4node(
    QFileSystemModelPrivate::Fetching *self) {
  return self->node;
}

//  writes the data member const QFileSystemNode *
//      QFileSystemModelPrivate::Fetching::node
extern "C" Q_DECL_EXPORT
void ritual_set_23QFileSystemModelPrivate8Fetching4node(
    QFileSystemModelPrivate::Fetching *self,
    const QFileSystemModelPrivate::QFileSystemNode *value) {
  self->node = value;
}

//  QList<QFileSystemModelPrivate::Fetching>::QList()
extern "C" Q_DECL_EXPORT
QList<QFileSystemModelPrivate::Fetching> *ritual_list_make_QFileSystemModelPrivate__Fetching() {
  return new QList<QFileSystemModelPrivate::Fetching>();
}

//  void QList<QFileSystemModelPrivate::Fetching>::append(const
//      QFileSystemModelPrivate::Fetching &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QFileSystemModelPrivate__Fetching(
    QList<QFileSystemModelPrivate::Fetching> *self,
    const QFileSystemModelPrivate::Fetching *element) {
  self->append(*element);
}

//  qsizetype QList<QFileSystemModelPrivate::Fetching>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QFileSystemModelPrivate__Fetching(
    const QList<QFileSystemModelPrivate::Fetching> *self) {
  return self->size();
}

//  const QFileSystemModelPrivate::Fetching
//      &QList<QFileSystemModelPrivate::Fetching>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QFileSystemModelPrivate::Fetching *ritual_list_at_QFileSystemModelPrivate__Fetching(
    const QList<QFileSystemModelPrivate::Fetching> *self,
    long long index) {
  return new QFileSystemModelPrivate::Fetching(self->at(index));
}

//  QList<QFileSystemModelPrivate::Fetching>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QFileSystemModelPrivate__Fetching(
    QList<QFileSystemModelPrivate::Fetching> *self) {
  delete self;
}

#endif  // QT_CONFIG(filesystemmodel)
#endif  // QT_CONFIG(filesystemmodel)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(filesystemmodel)
#if QT_CONFIG(filesystemmodel)

//  the QMetaType of QFileSystemModelPrivate::Fetching, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QFileSystemModelPrivate_Fetching() {
  return new QMetaType(QMetaType::fromType<QFileSystemModelPrivate::Fetching>());
}

//  the QMetaType of QList<QFileSystemModelPrivate::Fetching>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QFileSystemModelPrivate__Fetching() {
  return new QMetaType(QMetaType::fromType<QList<QFileSystemModelPrivate::Fetching>>());
}

//  the QMetaSequence of QList<QFileSystemModelPrivate::Fetching>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QFileSystemModelPrivate__Fetching() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QFileSystemModelPrivate::Fetching>>());
}

#endif  // QT_CONFIG(filesystemmodel)
#endif  // QT_CONFIG(filesystemmodel)
