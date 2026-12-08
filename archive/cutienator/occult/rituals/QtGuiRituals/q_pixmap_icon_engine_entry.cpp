//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qicon_p.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtGui/qtguiglobal.h>
#include <QtGui/private/qtguiglobal_p.h>
#if !defined(QT_NO_ICON)
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qicon_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qpixmap.h>
#include <QtCore/qstring.h>
#include <QtCore/qsize.h>
#include <QtGui/qimage.h>

//  QPixmapIconEngineEntry::QPixmapIconEngineEntry()
extern "C" Q_DECL_EXPORT
QPixmapIconEngineEntry *ritual_ZN22QPixmapIconEngineEntryC1Ev() {
  return new QPixmapIconEngineEntry();
}

//  QPixmapIconEngineEntry::QPixmapIconEngineEntry(const QPixmap &pm,
//      QIcon::Mode m, QIcon::State s)
extern "C" Q_DECL_EXPORT
QPixmapIconEngineEntry *ritual_ZN22QPixmapIconEngineEntryC1ERK7QPixmapN5QIcon4ModeENS3_5StateE(
    const QPixmap *pm,
    QIcon::Mode m,
    QIcon::State s) {
  return new QPixmapIconEngineEntry(*pm, m, s);
}

//  QPixmapIconEngineEntry::QPixmapIconEngineEntry(const QString &file, const
//      QSize &sz, QIcon::Mode m, QIcon::State s)
extern "C" Q_DECL_EXPORT
QPixmapIconEngineEntry *ritual_ZN22QPixmapIconEngineEntryC1ERK7QStringRK5QSizeN5QIcon4ModeENS6_5StateE(
    const QString *file,
    const QSize *sz,
    QIcon::Mode m,
    QIcon::State s) {
  return new QPixmapIconEngineEntry(*file, *sz, m, s);
}

//  QPixmapIconEngineEntry::QPixmapIconEngineEntry(const QString &file, const
//      QImage &image, QIcon::Mode m, QIcon::State s)
extern "C" Q_DECL_EXPORT
QPixmapIconEngineEntry *ritual_ZN22QPixmapIconEngineEntryC1ERK7QStringRK6QImageN5QIcon4ModeENS6_5StateE(
    const QString *file,
    const QImage *image,
    QIcon::Mode m,
    QIcon::State s) {
  return new QPixmapIconEngineEntry(*file, *image, m, s);
}

//  QPixmapIconEngineEntry::~QPixmapIconEngineEntry()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QPixmapIconEngineEntryD1Ev(QPixmapIconEngineEntry *self) {
  delete self;
}

#endif  // !defined(QT_NO_ICON)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !defined(QT_NO_ICON)
#include <QtCore/qlist.h>

//  QPixmapIconEngineEntry::QPixmapIconEngineEntry(const
//      QPixmapIconEngineEntry &other)
extern "C" Q_DECL_EXPORT
QPixmapIconEngineEntry *ritual_ZN22QPixmapIconEngineEntryC1ERKS_(
    const QPixmapIconEngineEntry *other) {
  return new QPixmapIconEngineEntry(*other);
}

//  reads the data member QPixmap QPixmapIconEngineEntry::pixmap
extern "C" Q_DECL_EXPORT
QPixmap *ritual_get_22QPixmapIconEngineEntry6pixmap(
    QPixmapIconEngineEntry *self) {
  return &self->pixmap;
}

//  writes the data member QPixmap QPixmapIconEngineEntry::pixmap
extern "C" Q_DECL_EXPORT
void ritual_set_22QPixmapIconEngineEntry6pixmap(
    QPixmapIconEngineEntry *self,
    const QPixmap *value) {
  self->pixmap = *value;
}

//  reads the data member QString QPixmapIconEngineEntry::fileName
extern "C" Q_DECL_EXPORT
QString *ritual_get_22QPixmapIconEngineEntry8fileName(
    QPixmapIconEngineEntry *self) {
  return new QString(self->fileName);
}

//  writes the data member QString QPixmapIconEngineEntry::fileName
extern "C" Q_DECL_EXPORT
void ritual_set_22QPixmapIconEngineEntry8fileName(
    QPixmapIconEngineEntry *self,
    const QString *value) {
  self->fileName = *value;
}

//  reads the data member QSize QPixmapIconEngineEntry::size
extern "C" Q_DECL_EXPORT
QSize *ritual_get_22QPixmapIconEngineEntry4size(
    QPixmapIconEngineEntry *self) {
  return &self->size;
}

//  writes the data member QSize QPixmapIconEngineEntry::size
extern "C" Q_DECL_EXPORT
void ritual_set_22QPixmapIconEngineEntry4size(
    QPixmapIconEngineEntry *self,
    const QSize *value) {
  self->size = *value;
}

//  reads the data member QIcon::Mode QPixmapIconEngineEntry::mode
extern "C" Q_DECL_EXPORT
QIcon::Mode ritual_get_22QPixmapIconEngineEntry4mode(
    QPixmapIconEngineEntry *self) {
  return self->mode;
}

//  writes the data member QIcon::Mode QPixmapIconEngineEntry::mode
extern "C" Q_DECL_EXPORT
void ritual_set_22QPixmapIconEngineEntry4mode(
    QPixmapIconEngineEntry *self,
    QIcon::Mode value) {
  self->mode = value;
}

//  reads the data member QIcon::State QPixmapIconEngineEntry::state
extern "C" Q_DECL_EXPORT
QIcon::State ritual_get_22QPixmapIconEngineEntry5state(
    QPixmapIconEngineEntry *self) {
  return self->state;
}

//  writes the data member QIcon::State QPixmapIconEngineEntry::state
extern "C" Q_DECL_EXPORT
void ritual_set_22QPixmapIconEngineEntry5state(
    QPixmapIconEngineEntry *self,
    QIcon::State value) {
  self->state = value;
}

//  QList<QPixmapIconEngineEntry>::QList()
extern "C" Q_DECL_EXPORT
QList<QPixmapIconEngineEntry> *ritual_list_make_QPixmapIconEngineEntry() {
  return new QList<QPixmapIconEngineEntry>();
}

//  void QList<QPixmapIconEngineEntry>::append(const QPixmapIconEngineEntry
//      &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QPixmapIconEngineEntry(
    QList<QPixmapIconEngineEntry> *self,
    const QPixmapIconEngineEntry *element) {
  self->append(*element);
}

//  qsizetype QList<QPixmapIconEngineEntry>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QPixmapIconEngineEntry(
    const QList<QPixmapIconEngineEntry> *self) {
  return self->size();
}

//  const QPixmapIconEngineEntry &QList<QPixmapIconEngineEntry>::at(qsizetype
//      i) const
extern "C" Q_DECL_EXPORT
QPixmapIconEngineEntry *ritual_list_at_QPixmapIconEngineEntry(
    const QList<QPixmapIconEngineEntry> *self,
    long long index) {
  return new QPixmapIconEngineEntry(self->at(index));
}

//  QList<QPixmapIconEngineEntry>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QPixmapIconEngineEntry(
    QList<QPixmapIconEngineEntry> *self) {
  delete self;
}

#endif  // !defined(QT_NO_ICON)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !defined(QT_NO_ICON)

//  the QMetaType of QPixmapIconEngineEntry, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QPixmapIconEngineEntry() {
  return new QMetaType(QMetaType::fromType<QPixmapIconEngineEntry>());
}

//  the QMetaType of QList<QPixmapIconEngineEntry>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QPixmapIconEngineEntry() {
  return new QMetaType(QMetaType::fromType<QList<QPixmapIconEngineEntry>>());
}

//  the QMetaSequence of QList<QPixmapIconEngineEntry>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QPixmapIconEngineEntry() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QPixmapIconEngineEntry>>());
}

#endif  // !defined(QT_NO_ICON)
