//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qstatictext_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qstatictext_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QStaticTextItem::QStaticTextItem()
extern "C" Q_DECL_EXPORT
QStaticTextItem *ritual_ZN15QStaticTextItemC1Ev() {
  return new QStaticTextItem();
}

//  void QStaticTextItem::setUserData(QStaticTextUserData *newUserData)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QStaticTextItem11setUserDataEP19QStaticTextUserData(
    QStaticTextItem *self,
    QStaticTextUserData *newUserData) {
  self->setUserData(newUserData);
}

//  QStaticTextUserData *QStaticTextItem::userData() const
extern "C" Q_DECL_EXPORT
QStaticTextUserData *ritual_ZNK15QStaticTextItem8userDataEv(
    const QStaticTextItem *self) {
  return self->userData();
}

//  void QStaticTextItem::setFontEngine(QFontEngine *fe)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QStaticTextItem13setFontEngineEP11QFontEngine(
    QStaticTextItem *self,
    QFontEngine *fe) {
  self->setFontEngine(fe);
}

//  QFontEngine *QStaticTextItem::fontEngine() const
extern "C" Q_DECL_EXPORT
QFontEngine *ritual_ZNK15QStaticTextItem10fontEngineEv(
    const QStaticTextItem *self) {
  return self->fontEngine();
}

//  QStaticTextItem::~QStaticTextItem()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QStaticTextItemD1Ev(QStaticTextItem *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtGui/qfont.h>
#include <QtGui/qcolor.h>

//  QStaticTextItem::QStaticTextItem(const QStaticTextItem &other)
extern "C" Q_DECL_EXPORT
QStaticTextItem *ritual_ZN15QStaticTextItemC1ERKS_(
    const QStaticTextItem *other) {
  return new QStaticTextItem(*other);
}

//  reads the data member int QStaticTextItem::numGlyphs
extern "C" Q_DECL_EXPORT
int ritual_get_15QStaticTextItem9numGlyphs(QStaticTextItem *self) {
  return self->numGlyphs;
}

//  writes the data member int QStaticTextItem::numGlyphs
extern "C" Q_DECL_EXPORT
void ritual_set_15QStaticTextItem9numGlyphs(
    QStaticTextItem *self,
    int value) {
  self->numGlyphs = value;
}

//  reads the data member QFont QStaticTextItem::font
extern "C" Q_DECL_EXPORT
QFont *ritual_get_15QStaticTextItem4font(QStaticTextItem *self) {
  return &self->font;
}

//  writes the data member QFont QStaticTextItem::font
extern "C" Q_DECL_EXPORT
void ritual_set_15QStaticTextItem4font(
    QStaticTextItem *self,
    const QFont *value) {
  self->font = *value;
}

//  reads the data member QColor QStaticTextItem::color
extern "C" Q_DECL_EXPORT
QColor *ritual_get_15QStaticTextItem5color(QStaticTextItem *self) {
  return &self->color;
}

//  writes the data member QColor QStaticTextItem::color
extern "C" Q_DECL_EXPORT
void ritual_set_15QStaticTextItem5color(
    QStaticTextItem *self,
    const QColor *value) {
  self->color = *value;
}

//  reads the data member char QStaticTextItem::useBackendOptimizations
extern "C" Q_DECL_EXPORT
char ritual_get_15QStaticTextItem23useBackendOptimizations(
    QStaticTextItem *self) {
  return self->useBackendOptimizations;
}

//  writes the data member char QStaticTextItem::useBackendOptimizations
extern "C" Q_DECL_EXPORT
void ritual_set_15QStaticTextItem23useBackendOptimizations(
    QStaticTextItem *self,
    char value) {
  self->useBackendOptimizations = value;
}

//  reads the data member char QStaticTextItem::userDataNeedsUpdate
extern "C" Q_DECL_EXPORT
char ritual_get_15QStaticTextItem19userDataNeedsUpdate(
    QStaticTextItem *self) {
  return self->userDataNeedsUpdate;
}

//  writes the data member char QStaticTextItem::userDataNeedsUpdate
extern "C" Q_DECL_EXPORT
void ritual_set_15QStaticTextItem19userDataNeedsUpdate(
    QStaticTextItem *self,
    char value) {
  self->userDataNeedsUpdate = value;
}

//  reads the data member char QStaticTextItem::usesRawFont
extern "C" Q_DECL_EXPORT
char ritual_get_15QStaticTextItem11usesRawFont(QStaticTextItem *self) {
  return self->usesRawFont;
}

//  writes the data member char QStaticTextItem::usesRawFont
extern "C" Q_DECL_EXPORT
void ritual_set_15QStaticTextItem11usesRawFont(
    QStaticTextItem *self,
    char value) {
  self->usesRawFont = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QStaticTextItem, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QStaticTextItem() {
  return new QMetaType(QMetaType::fromType<QStaticTextItem>());
}
