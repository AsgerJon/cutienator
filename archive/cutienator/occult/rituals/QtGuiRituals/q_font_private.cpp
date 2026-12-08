//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qfont_p.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qfont_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qfont.h>

//  QFontPrivate::QFontPrivate()
extern "C" Q_DECL_EXPORT
QFontPrivate *ritual_ZN12QFontPrivateC1Ev() {
  return new QFontPrivate();
}

//  QFontPrivate::QFontPrivate(const QFontPrivate &other)
extern "C" Q_DECL_EXPORT
QFontPrivate *ritual_ZN12QFontPrivateC1ERKS_(const QFontPrivate *other) {
  return new QFontPrivate(*other);
}

//  QFontPrivate::~QFontPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QFontPrivateD1Ev(QFontPrivate *self) {
  delete self;
}

//  QFontEngine *QFontPrivate::engineForScript(int script) const
extern "C" Q_DECL_EXPORT
QFontEngine *ritual_ZNK12QFontPrivate15engineForScriptEi(
    const QFontPrivate *self,
    int script) {
  return self->engineForScript(script);
}

//  QFontEngine *QFontPrivate::engineForCharacter(char32_t c,
//      EngineQueryOptions opt) const
extern "C" Q_DECL_EXPORT
QFontEngine *ritual_ZNK12QFontPrivate18engineForCharacterEDi6QFlagsINS_17EngineQueryOptionEE(
    const QFontPrivate *self,
    char32_t c,
    int opt) {
  return self->engineForCharacter(
      c,
      QFlags<QFontPrivate::EngineQueryOption>::fromInt(opt));
}

//  void QFontPrivate::alterCharForCapitalization(QChar &c) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK12QFontPrivate26alterCharForCapitalizationER5QChar(
    const QFontPrivate *self,
    QChar *c) {
  self->alterCharForCapitalization(*c);
}

//  QFont QFontPrivate::smallCapsFont() const
extern "C" Q_DECL_EXPORT
QFont *ritual_ZNK12QFontPrivate13smallCapsFontEv(const QFontPrivate *self) {
  return new QFont(self->smallCapsFont());
}

//  QFontPrivate *QFontPrivate::smallCapsFontPrivate() const
extern "C" Q_DECL_EXPORT
QFontPrivate *ritual_ZNK12QFontPrivate20smallCapsFontPrivateEv(
    const QFontPrivate *self) {
  return self->smallCapsFontPrivate();
}

//  QFontPrivate *QFontPrivate::get(const QFont &font)
extern "C" Q_DECL_EXPORT
QFontPrivate *ritual_ZN12QFontPrivate3getERK5QFont(const QFont *font) {
  return QFontPrivate::get(*font);
}

//  void QFontPrivate::resolve(uint mask, const QFontPrivate *other)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QFontPrivate7resolveEjPKS_(
    QFontPrivate *self,
    uint mask,
    const QFontPrivate *other) {
  self->resolve(mask, other);
}

//  void QFontPrivate::detachButKeepEngineData(QFont *font)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QFontPrivate23detachButKeepEngineDataEP5QFont(QFont *font) {
  QFontPrivate::detachButKeepEngineData(font);
}

//  void QFontPrivate::setFeature(QFont::Tag tag, quint32 value)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QFontPrivate10setFeatureEN5QFont3TagEj(
    QFontPrivate *self,
    const QFont::Tag *tag,
    quint32 value) {
  self->setFeature(*tag, value);
}

//  void QFontPrivate::unsetFeature(QFont::Tag tag)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QFontPrivate12unsetFeatureEN5QFont3TagE(
    QFontPrivate *self,
    const QFont::Tag *tag) {
  self->unsetFeature(*tag);
}

//  void QFontPrivate::setVariableAxis(QFont::Tag tag, float value)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QFontPrivate15setVariableAxisEN5QFont3TagEf(
    QFontPrivate *self,
    const QFont::Tag *tag,
    float value) {
  self->setVariableAxis(*tag, value);
}

//  void QFontPrivate::unsetVariableAxis(QFont::Tag tag)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QFontPrivate17unsetVariableAxisEN5QFont3TagE(
    QFontPrivate *self,
    const QFont::Tag *tag) {
  self->unsetVariableAxis(*tag);
}

//  bool QFontPrivate::hasVariableAxis(QFont::Tag tag, float value) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK12QFontPrivate15hasVariableAxisEN5QFont3TagEf(
    const QFontPrivate *self,
    const QFont::Tag *tag,
    float value) {
  return self->hasVariableAxis(*tag, value);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qatomic.h>
#include <QtGui/private/qfixed_p.h>

//  reads the data member QAtomicInt QFontPrivate::ref
extern "C" Q_DECL_EXPORT
QAtomicInt *ritual_get_12QFontPrivate3ref(QFontPrivate *self) {
  return &self->ref;
}

//  writes the data member QAtomicInt QFontPrivate::ref
extern "C" Q_DECL_EXPORT
void ritual_set_12QFontPrivate3ref(
    QFontPrivate *self,
    const QAtomicInt *value) {
  self->ref = *value;
}

//  reads the data member QFontDef QFontPrivate::request
extern "C" Q_DECL_EXPORT
QFontDef *ritual_get_12QFontPrivate7request(QFontPrivate *self) {
  return &self->request;
}

//  writes the data member QFontDef QFontPrivate::request
extern "C" Q_DECL_EXPORT
void ritual_set_12QFontPrivate7request(
    QFontPrivate *self,
    const QFontDef *value) {
  self->request = *value;
}

//  reads the data member QFontEngineData * QFontPrivate::engineData
extern "C" Q_DECL_EXPORT
QFontEngineData *ritual_get_12QFontPrivate10engineData(QFontPrivate *self) {
  return self->engineData;
}

//  writes the data member QFontEngineData * QFontPrivate::engineData
extern "C" Q_DECL_EXPORT
void ritual_set_12QFontPrivate10engineData(
    QFontPrivate *self,
    QFontEngineData *value) {
  self->engineData = value;
}

//  reads the data member int QFontPrivate::dpi
extern "C" Q_DECL_EXPORT
int ritual_get_12QFontPrivate3dpi(QFontPrivate *self) {
  return self->dpi;
}

//  writes the data member int QFontPrivate::dpi
extern "C" Q_DECL_EXPORT
void ritual_set_12QFontPrivate3dpi(QFontPrivate *self, int value) {
  self->dpi = value;
}

//  reads the data member uint QFontPrivate::underline
extern "C" Q_DECL_EXPORT
uint ritual_get_12QFontPrivate9underline(QFontPrivate *self) {
  return self->underline;
}

//  writes the data member uint QFontPrivate::underline
extern "C" Q_DECL_EXPORT
void ritual_set_12QFontPrivate9underline(QFontPrivate *self, uint value) {
  self->underline = value;
}

//  reads the data member uint QFontPrivate::overline
extern "C" Q_DECL_EXPORT
uint ritual_get_12QFontPrivate8overline(QFontPrivate *self) {
  return self->overline;
}

//  writes the data member uint QFontPrivate::overline
extern "C" Q_DECL_EXPORT
void ritual_set_12QFontPrivate8overline(QFontPrivate *self, uint value) {
  self->overline = value;
}

//  reads the data member uint QFontPrivate::strikeOut
extern "C" Q_DECL_EXPORT
uint ritual_get_12QFontPrivate9strikeOut(QFontPrivate *self) {
  return self->strikeOut;
}

//  writes the data member uint QFontPrivate::strikeOut
extern "C" Q_DECL_EXPORT
void ritual_set_12QFontPrivate9strikeOut(QFontPrivate *self, uint value) {
  self->strikeOut = value;
}

//  reads the data member uint QFontPrivate::kerning
extern "C" Q_DECL_EXPORT
uint ritual_get_12QFontPrivate7kerning(QFontPrivate *self) {
  return self->kerning;
}

//  writes the data member uint QFontPrivate::kerning
extern "C" Q_DECL_EXPORT
void ritual_set_12QFontPrivate7kerning(QFontPrivate *self, uint value) {
  self->kerning = value;
}

//  reads the data member uint QFontPrivate::capital
extern "C" Q_DECL_EXPORT
uint ritual_get_12QFontPrivate7capital(QFontPrivate *self) {
  return self->capital;
}

//  writes the data member uint QFontPrivate::capital
extern "C" Q_DECL_EXPORT
void ritual_set_12QFontPrivate7capital(QFontPrivate *self, uint value) {
  self->capital = value;
}

//  reads the data member bool QFontPrivate::letterSpacingIsAbsolute
extern "C" Q_DECL_EXPORT
bool ritual_get_12QFontPrivate23letterSpacingIsAbsolute(QFontPrivate *self) {
  return self->letterSpacingIsAbsolute;
}

//  writes the data member bool QFontPrivate::letterSpacingIsAbsolute
extern "C" Q_DECL_EXPORT
void ritual_set_12QFontPrivate23letterSpacingIsAbsolute(
    QFontPrivate *self,
    bool value) {
  self->letterSpacingIsAbsolute = value;
}

//  reads the data member QFixed QFontPrivate::letterSpacing
extern "C" Q_DECL_EXPORT
QFixed *ritual_get_12QFontPrivate13letterSpacing(QFontPrivate *self) {
  return &self->letterSpacing;
}

//  writes the data member QFixed QFontPrivate::letterSpacing
extern "C" Q_DECL_EXPORT
void ritual_set_12QFontPrivate13letterSpacing(
    QFontPrivate *self,
    const QFixed *value) {
  self->letterSpacing = *value;
}

//  reads the data member QFixed QFontPrivate::wordSpacing
extern "C" Q_DECL_EXPORT
QFixed *ritual_get_12QFontPrivate11wordSpacing(QFontPrivate *self) {
  return &self->wordSpacing;
}

//  writes the data member QFixed QFontPrivate::wordSpacing
extern "C" Q_DECL_EXPORT
void ritual_set_12QFontPrivate11wordSpacing(
    QFontPrivate *self,
    const QFixed *value) {
  self->wordSpacing = *value;
}

//  reads the data member QFontPrivate * QFontPrivate::scFont
extern "C" Q_DECL_EXPORT
QFontPrivate *ritual_get_12QFontPrivate6scFont(QFontPrivate *self) {
  return self->scFont;
}

//  writes the data member QFontPrivate * QFontPrivate::scFont
extern "C" Q_DECL_EXPORT
void ritual_set_12QFontPrivate6scFont(
    QFontPrivate *self,
    QFontPrivate *value) {
  self->scFont = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QFontPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QFontPrivate() {
  return new QMetaType(QMetaType::fromType<QFontPrivate>());
}
