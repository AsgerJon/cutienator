//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qtextengine_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qtextengine_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>

//  QTextEngine::LayoutData::LayoutData(const QString &str, void
//      **stack_memory, qsizetype mem_size)
extern "C" Q_DECL_EXPORT
QTextEngine::LayoutData *ritual_ZN11QTextEngine10LayoutDataC1ERK7QStringPPvx(
    const QString *str,
    void **stack_memory,
    qsizetype mem_size) {
  return new QTextEngine::LayoutData(*str, stack_memory, mem_size);
}

//  QTextEngine::LayoutData::LayoutData()
extern "C" Q_DECL_EXPORT
QTextEngine::LayoutData *ritual_ZN11QTextEngine10LayoutDataC1Ev() {
  return new QTextEngine::LayoutData();
}

//  QTextEngine::LayoutData::~LayoutData()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QTextEngine10LayoutDataD1Ev(QTextEngine::LayoutData *self) {
  delete self;
}

//  bool QTextEngine::LayoutData::reallocate(int totalGlyphs)
extern "C" Q_DECL_EXPORT
bool ritual_ZN11QTextEngine10LayoutData10reallocateEi(
    QTextEngine::LayoutData *self,
    int totalGlyphs) {
  return self->reallocate(totalGlyphs);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtGui/private/qfixed_p.h>
#include <QtCore/qlist.h>

//  QTextEngine::LayoutData::LayoutData(const QTextEngine::LayoutData &other)
extern "C" Q_DECL_EXPORT
QTextEngine::LayoutData *ritual_ZN11QTextEngine10LayoutDataC1ERKS0_(
    const QTextEngine::LayoutData *other) {
  return new QTextEngine::LayoutData(*other);
}

//  reads the data member QScriptItemArray QTextEngine::LayoutData::items
extern "C" Q_DECL_EXPORT
QList<QScriptItem> *ritual_get_11QTextEngine10LayoutData5items(
    QTextEngine::LayoutData *self) {
  return &self->items;
}

//  writes the data member QScriptItemArray QTextEngine::LayoutData::items
extern "C" Q_DECL_EXPORT
void ritual_set_11QTextEngine10LayoutData5items(
    QTextEngine::LayoutData *self,
    const QList<QScriptItem> *value) {
  self->items = *value;
}

//  reads the data member qsizetype QTextEngine::LayoutData::allocated
extern "C" Q_DECL_EXPORT
qsizetype ritual_get_11QTextEngine10LayoutData9allocated(
    QTextEngine::LayoutData *self) {
  return self->allocated;
}

//  writes the data member qsizetype QTextEngine::LayoutData::allocated
extern "C" Q_DECL_EXPORT
void ritual_set_11QTextEngine10LayoutData9allocated(
    QTextEngine::LayoutData *self,
    qsizetype value) {
  self->allocated = value;
}

//  reads the data member qsizetype QTextEngine::LayoutData::available_glyphs
extern "C" Q_DECL_EXPORT
qsizetype ritual_get_11QTextEngine10LayoutData16available_glyphs(
    QTextEngine::LayoutData *self) {
  return self->available_glyphs;
}

//  writes the data member qsizetype
//      QTextEngine::LayoutData::available_glyphs
extern "C" Q_DECL_EXPORT
void ritual_set_11QTextEngine10LayoutData16available_glyphs(
    QTextEngine::LayoutData *self,
    qsizetype value) {
  self->available_glyphs = value;
}

//  reads the data member void ** QTextEngine::LayoutData::memory
extern "C" Q_DECL_EXPORT
void **ritual_get_11QTextEngine10LayoutData6memory(
    QTextEngine::LayoutData *self) {
  return self->memory;
}

//  writes the data member void ** QTextEngine::LayoutData::memory
extern "C" Q_DECL_EXPORT
void ritual_set_11QTextEngine10LayoutData6memory(
    QTextEngine::LayoutData *self,
    void **value) {
  self->memory = value;
}

//  reads the data member QGlyphLayout QTextEngine::LayoutData::glyphLayout
extern "C" Q_DECL_EXPORT
QGlyphLayout *ritual_get_11QTextEngine10LayoutData11glyphLayout(
    QTextEngine::LayoutData *self) {
  return &self->glyphLayout;
}

//  writes the data member QGlyphLayout QTextEngine::LayoutData::glyphLayout
extern "C" Q_DECL_EXPORT
void ritual_set_11QTextEngine10LayoutData11glyphLayout(
    QTextEngine::LayoutData *self,
    const QGlyphLayout *value) {
  self->glyphLayout = *value;
}

//  reads the data member int QTextEngine::LayoutData::used
extern "C" Q_DECL_EXPORT
int ritual_get_11QTextEngine10LayoutData4used(
    QTextEngine::LayoutData *self) {
  return self->used;
}

//  writes the data member int QTextEngine::LayoutData::used
extern "C" Q_DECL_EXPORT
void ritual_set_11QTextEngine10LayoutData4used(
    QTextEngine::LayoutData *self,
    int value) {
  self->used = value;
}

//  reads the data member uint QTextEngine::LayoutData::hasBidi
extern "C" Q_DECL_EXPORT
uint ritual_get_11QTextEngine10LayoutData7hasBidi(
    QTextEngine::LayoutData *self) {
  return self->hasBidi;
}

//  writes the data member uint QTextEngine::LayoutData::hasBidi
extern "C" Q_DECL_EXPORT
void ritual_set_11QTextEngine10LayoutData7hasBidi(
    QTextEngine::LayoutData *self,
    uint value) {
  self->hasBidi = value;
}

//  reads the data member uint QTextEngine::LayoutData::layoutState
extern "C" Q_DECL_EXPORT
uint ritual_get_11QTextEngine10LayoutData11layoutState(
    QTextEngine::LayoutData *self) {
  return self->layoutState;
}

//  writes the data member uint QTextEngine::LayoutData::layoutState
extern "C" Q_DECL_EXPORT
void ritual_set_11QTextEngine10LayoutData11layoutState(
    QTextEngine::LayoutData *self,
    uint value) {
  self->layoutState = value;
}

//  reads the data member uint QTextEngine::LayoutData::memory_on_stack
extern "C" Q_DECL_EXPORT
uint ritual_get_11QTextEngine10LayoutData15memory_on_stack(
    QTextEngine::LayoutData *self) {
  return self->memory_on_stack;
}

//  writes the data member uint QTextEngine::LayoutData::memory_on_stack
extern "C" Q_DECL_EXPORT
void ritual_set_11QTextEngine10LayoutData15memory_on_stack(
    QTextEngine::LayoutData *self,
    uint value) {
  self->memory_on_stack = value;
}

//  reads the data member uint QTextEngine::LayoutData::haveCharAttributes
extern "C" Q_DECL_EXPORT
uint ritual_get_11QTextEngine10LayoutData18haveCharAttributes(
    QTextEngine::LayoutData *self) {
  return self->haveCharAttributes;
}

//  writes the data member uint QTextEngine::LayoutData::haveCharAttributes
extern "C" Q_DECL_EXPORT
void ritual_set_11QTextEngine10LayoutData18haveCharAttributes(
    QTextEngine::LayoutData *self,
    uint value) {
  self->haveCharAttributes = value;
}

//  reads the data member QFixed QTextEngine::LayoutData::currentMaxWidth
extern "C" Q_DECL_EXPORT
QFixed *ritual_get_11QTextEngine10LayoutData15currentMaxWidth(
    QTextEngine::LayoutData *self) {
  return &self->currentMaxWidth;
}

//  writes the data member QFixed QTextEngine::LayoutData::currentMaxWidth
extern "C" Q_DECL_EXPORT
void ritual_set_11QTextEngine10LayoutData15currentMaxWidth(
    QTextEngine::LayoutData *self,
    const QFixed *value) {
  self->currentMaxWidth = *value;
}

//  reads the data member QString QTextEngine::LayoutData::string
extern "C" Q_DECL_EXPORT
QString *ritual_get_11QTextEngine10LayoutData6string(
    QTextEngine::LayoutData *self) {
  return new QString(self->string);
}

//  writes the data member QString QTextEngine::LayoutData::string
extern "C" Q_DECL_EXPORT
void ritual_set_11QTextEngine10LayoutData6string(
    QTextEngine::LayoutData *self,
    const QString *value) {
  self->string = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QTextEngine::LayoutData, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QTextEngine_LayoutData() {
  return new QMetaType(QMetaType::fromType<QTextEngine::LayoutData>());
}
