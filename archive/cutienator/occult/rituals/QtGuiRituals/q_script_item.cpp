//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qtextengine_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qtextengine_p.h>
#include <QtGui/private/qfixed_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QScriptItem::QScriptItem(int p, QScriptAnalysis a)
extern "C" Q_DECL_EXPORT
QScriptItem *ritual_ZN11QScriptItemC1Ei15QScriptAnalysis(
    int p,
    const QScriptAnalysis *a) {
  return new QScriptItem(p, *a);
}

//  QFixed QScriptItem::height() const
extern "C" Q_DECL_EXPORT
QFixed *ritual_ZNK11QScriptItem6heightEv(const QScriptItem *self) {
  return new QFixed(self->height());
}

//  QScriptItem::QScriptItem()
extern "C" Q_DECL_EXPORT
QScriptItem *ritual_ZN11QScriptItemC1Ev() {
  return new QScriptItem();
}

//  QScriptItem::~QScriptItem()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QScriptItemD1Ev(QScriptItem *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  QScriptItem::QScriptItem(const QScriptItem &other)
extern "C" Q_DECL_EXPORT
QScriptItem *ritual_ZN11QScriptItemC1ERKS_(const QScriptItem *other) {
  return new QScriptItem(*other);
}

//  reads the data member int QScriptItem::position
extern "C" Q_DECL_EXPORT
int ritual_get_11QScriptItem8position(QScriptItem *self) {
  return self->position;
}

//  writes the data member int QScriptItem::position
extern "C" Q_DECL_EXPORT
void ritual_set_11QScriptItem8position(QScriptItem *self, int value) {
  self->position = value;
}

//  reads the data member QScriptAnalysis QScriptItem::analysis
extern "C" Q_DECL_EXPORT
QScriptAnalysis *ritual_get_11QScriptItem8analysis(QScriptItem *self) {
  return &self->analysis;
}

//  writes the data member QScriptAnalysis QScriptItem::analysis
extern "C" Q_DECL_EXPORT
void ritual_set_11QScriptItem8analysis(
    QScriptItem *self,
    const QScriptAnalysis *value) {
  self->analysis = *value;
}

//  reads the data member unsigned short QScriptItem::num_glyphs
extern "C" Q_DECL_EXPORT
unsigned short ritual_get_11QScriptItem10num_glyphs(QScriptItem *self) {
  return self->num_glyphs;
}

//  writes the data member unsigned short QScriptItem::num_glyphs
extern "C" Q_DECL_EXPORT
void ritual_set_11QScriptItem10num_glyphs(
    QScriptItem *self,
    unsigned short value) {
  self->num_glyphs = value;
}

//  reads the data member QFixed QScriptItem::descent
extern "C" Q_DECL_EXPORT
QFixed *ritual_get_11QScriptItem7descent(QScriptItem *self) {
  return &self->descent;
}

//  writes the data member QFixed QScriptItem::descent
extern "C" Q_DECL_EXPORT
void ritual_set_11QScriptItem7descent(
    QScriptItem *self,
    const QFixed *value) {
  self->descent = *value;
}

//  reads the data member QFixed QScriptItem::ascent
extern "C" Q_DECL_EXPORT
QFixed *ritual_get_11QScriptItem6ascent(QScriptItem *self) {
  return &self->ascent;
}

//  writes the data member QFixed QScriptItem::ascent
extern "C" Q_DECL_EXPORT
void ritual_set_11QScriptItem6ascent(
    QScriptItem *self,
    const QFixed *value) {
  self->ascent = *value;
}

//  reads the data member QFixed QScriptItem::leading
extern "C" Q_DECL_EXPORT
QFixed *ritual_get_11QScriptItem7leading(QScriptItem *self) {
  return &self->leading;
}

//  writes the data member QFixed QScriptItem::leading
extern "C" Q_DECL_EXPORT
void ritual_set_11QScriptItem7leading(
    QScriptItem *self,
    const QFixed *value) {
  self->leading = *value;
}

//  reads the data member QFixed QScriptItem::width
extern "C" Q_DECL_EXPORT
QFixed *ritual_get_11QScriptItem5width(QScriptItem *self) {
  return &self->width;
}

//  writes the data member QFixed QScriptItem::width
extern "C" Q_DECL_EXPORT
void ritual_set_11QScriptItem5width(QScriptItem *self, const QFixed *value) {
  self->width = *value;
}

//  reads the data member int QScriptItem::glyph_data_offset
extern "C" Q_DECL_EXPORT
int ritual_get_11QScriptItem17glyph_data_offset(QScriptItem *self) {
  return self->glyph_data_offset;
}

//  writes the data member int QScriptItem::glyph_data_offset
extern "C" Q_DECL_EXPORT
void ritual_set_11QScriptItem17glyph_data_offset(
    QScriptItem *self,
    int value) {
  self->glyph_data_offset = value;
}

//  QList<QScriptItem>::QList()
extern "C" Q_DECL_EXPORT
QList<QScriptItem> *ritual_list_make_QScriptItem() {
  return new QList<QScriptItem>();
}

//  void QList<QScriptItem>::append(const QScriptItem &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QScriptItem(
    QList<QScriptItem> *self,
    const QScriptItem *element) {
  self->append(*element);
}

//  qsizetype QList<QScriptItem>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QScriptItem(const QList<QScriptItem> *self) {
  return self->size();
}

//  const QScriptItem &QList<QScriptItem>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QScriptItem *ritual_list_at_QScriptItem(
    const QList<QScriptItem> *self,
    long long index) {
  return new QScriptItem(self->at(index));
}

//  QList<QScriptItem>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QScriptItem(QList<QScriptItem> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QScriptItem, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QScriptItem() {
  return new QMetaType(QMetaType::fromType<QScriptItem>());
}

//  the QMetaType of QList<QScriptItem>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QScriptItem() {
  return new QMetaType(QMetaType::fromType<QList<QScriptItem>>());
}

//  the QMetaSequence of QList<QScriptItem>, as QMetaSequence::fromContainer
//      gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QScriptItem() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QScriptItem>>());
}
