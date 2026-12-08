//  Written by dev_tooling.RitualGenerator from the records of
//  QtSvg/6.12.0/QtSvg/private/qsvgfont_p.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtSvg/private/qtsvgglobal_p.h>
#include <QtSvg/QtSvg>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSvg/private/qsvgfont_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtGui/qpainterpath.h>

//  QSvgGlyph::QSvgGlyph(const QString &unicode, const QPainterPath &path,
//      qreal horizAdvX)
extern "C" Q_DECL_EXPORT
QSvgGlyph *ritual_ZN9QSvgGlyphC1ERK7QStringRK12QPainterPathd(
    const QString *unicode,
    const QPainterPath *path,
    qreal horizAdvX) {
  return new QSvgGlyph(*unicode, *path, horizAdvX);
}

//  QSvgGlyph::QSvgGlyph()
extern "C" Q_DECL_EXPORT
QSvgGlyph *ritual_ZN9QSvgGlyphC1Ev() {
  return new QSvgGlyph();
}

//  QSvgGlyph::~QSvgGlyph()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QSvgGlyphD1Ev(QSvgGlyph *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  QSvgGlyph::QSvgGlyph(const QSvgGlyph &other)
extern "C" Q_DECL_EXPORT
QSvgGlyph *ritual_ZN9QSvgGlyphC1ERKS_(const QSvgGlyph *other) {
  return new QSvgGlyph(*other);
}

//  reads the data member QString QSvgGlyph::m_unicode
extern "C" Q_DECL_EXPORT
QString *ritual_get_9QSvgGlyph9m_unicode(QSvgGlyph *self) {
  return new QString(self->m_unicode);
}

//  writes the data member QString QSvgGlyph::m_unicode
extern "C" Q_DECL_EXPORT
void ritual_set_9QSvgGlyph9m_unicode(QSvgGlyph *self, const QString *value) {
  self->m_unicode = *value;
}

//  reads the data member QPainterPath QSvgGlyph::m_path
extern "C" Q_DECL_EXPORT
QPainterPath *ritual_get_9QSvgGlyph6m_path(QSvgGlyph *self) {
  return &self->m_path;
}

//  writes the data member QPainterPath QSvgGlyph::m_path
extern "C" Q_DECL_EXPORT
void ritual_set_9QSvgGlyph6m_path(
    QSvgGlyph *self,
    const QPainterPath *value) {
  self->m_path = *value;
}

//  reads the data member qreal QSvgGlyph::m_horizAdvX
extern "C" Q_DECL_EXPORT
qreal ritual_get_9QSvgGlyph11m_horizAdvX(QSvgGlyph *self) {
  return self->m_horizAdvX;
}

//  writes the data member qreal QSvgGlyph::m_horizAdvX
extern "C" Q_DECL_EXPORT
void ritual_set_9QSvgGlyph11m_horizAdvX(QSvgGlyph *self, qreal value) {
  self->m_horizAdvX = value;
}

//  QList<QSvgGlyph>::QList()
extern "C" Q_DECL_EXPORT
QList<QSvgGlyph> *ritual_list_make_QSvgGlyph() {
  return new QList<QSvgGlyph>();
}

//  void QList<QSvgGlyph>::append(const QSvgGlyph &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QSvgGlyph(
    QList<QSvgGlyph> *self,
    const QSvgGlyph *element) {
  self->append(*element);
}

//  qsizetype QList<QSvgGlyph>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QSvgGlyph(const QList<QSvgGlyph> *self) {
  return self->size();
}

//  const QSvgGlyph &QList<QSvgGlyph>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QSvgGlyph *ritual_list_at_QSvgGlyph(
    const QList<QSvgGlyph> *self,
    long long index) {
  return new QSvgGlyph(self->at(index));
}

//  QList<QSvgGlyph>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QSvgGlyph(QList<QSvgGlyph> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSvgGlyph, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSvgGlyph() {
  return new QMetaType(QMetaType::fromType<QSvgGlyph>());
}

//  the QMetaType of QList<QSvgGlyph>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QSvgGlyph() {
  return new QMetaType(QMetaType::fromType<QList<QSvgGlyph>>());
}

//  the QMetaSequence of QList<QSvgGlyph>, as QMetaSequence::fromContainer
//      gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QSvgGlyph() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QSvgGlyph>>());
}
