//  Written by dev_tooling.RitualGenerator from the records of
//  QtDesigner/6.12.0/QtDesigner/private/ui4_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtDesigner/QtDesigner>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDesigner/private/ui4_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>

//  DomFont::DomFont()
extern "C" Q_DECL_EXPORT
DomFont *ritual_ZN7DomFontC1Ev() {
  return new DomFont();
}

//  DomFont::~DomFont()
extern "C" Q_DECL_EXPORT
void ritual_ZN7DomFontD1Ev(DomFont *self) {
  delete self;
}

//  void DomFont::read(QXmlStreamReader &reader)
extern "C" Q_DECL_EXPORT
void ritual_ZN7DomFont4readER16QXmlStreamReader(
    DomFont *self,
    QXmlStreamReader *reader) {
  self->read(*reader);
}

//  void DomFont::write(QXmlStreamWriter &writer, const QString &tagName)
//      const
extern "C" Q_DECL_EXPORT
void ritual_ZNK7DomFont5writeER16QXmlStreamWriterRK7QString(
    const DomFont *self,
    QXmlStreamWriter *writer,
    const QString *tagName) {
  self->write(*writer, *tagName);
}

//  QString DomFont::elementFamily() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK7DomFont13elementFamilyEv(const DomFont *self) {
  return new QString(self->elementFamily());
}

//  void DomFont::setElementFamily(const QString &a)
extern "C" Q_DECL_EXPORT
void ritual_ZN7DomFont16setElementFamilyERK7QString(
    DomFont *self,
    const QString *a) {
  self->setElementFamily(*a);
}

//  bool DomFont::hasElementFamily() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK7DomFont16hasElementFamilyEv(const DomFont *self) {
  return self->hasElementFamily();
}

//  void DomFont::clearElementFamily()
extern "C" Q_DECL_EXPORT
void ritual_ZN7DomFont18clearElementFamilyEv(DomFont *self) {
  self->clearElementFamily();
}

//  int DomFont::elementPointSize() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK7DomFont16elementPointSizeEv(const DomFont *self) {
  return self->elementPointSize();
}

//  void DomFont::setElementPointSize(int a)
extern "C" Q_DECL_EXPORT
void ritual_ZN7DomFont19setElementPointSizeEi(DomFont *self, int a) {
  self->setElementPointSize(a);
}

//  bool DomFont::hasElementPointSize() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK7DomFont19hasElementPointSizeEv(const DomFont *self) {
  return self->hasElementPointSize();
}

//  void DomFont::clearElementPointSize()
extern "C" Q_DECL_EXPORT
void ritual_ZN7DomFont21clearElementPointSizeEv(DomFont *self) {
  self->clearElementPointSize();
}

//  int DomFont::elementWeight() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK7DomFont13elementWeightEv(const DomFont *self) {
  return self->elementWeight();
}

//  void DomFont::setElementWeight(int a)
extern "C" Q_DECL_EXPORT
void ritual_ZN7DomFont16setElementWeightEi(DomFont *self, int a) {
  self->setElementWeight(a);
}

//  bool DomFont::hasElementWeight() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK7DomFont16hasElementWeightEv(const DomFont *self) {
  return self->hasElementWeight();
}

//  void DomFont::clearElementWeight()
extern "C" Q_DECL_EXPORT
void ritual_ZN7DomFont18clearElementWeightEv(DomFont *self) {
  self->clearElementWeight();
}

//  bool DomFont::elementItalic() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK7DomFont13elementItalicEv(const DomFont *self) {
  return self->elementItalic();
}

//  void DomFont::setElementItalic(bool a)
extern "C" Q_DECL_EXPORT
void ritual_ZN7DomFont16setElementItalicEb(DomFont *self, bool a) {
  self->setElementItalic(a);
}

//  bool DomFont::hasElementItalic() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK7DomFont16hasElementItalicEv(const DomFont *self) {
  return self->hasElementItalic();
}

//  void DomFont::clearElementItalic()
extern "C" Q_DECL_EXPORT
void ritual_ZN7DomFont18clearElementItalicEv(DomFont *self) {
  self->clearElementItalic();
}

//  bool DomFont::elementBold() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK7DomFont11elementBoldEv(const DomFont *self) {
  return self->elementBold();
}

//  void DomFont::setElementBold(bool a)
extern "C" Q_DECL_EXPORT
void ritual_ZN7DomFont14setElementBoldEb(DomFont *self, bool a) {
  self->setElementBold(a);
}

//  bool DomFont::hasElementBold() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK7DomFont14hasElementBoldEv(const DomFont *self) {
  return self->hasElementBold();
}

//  void DomFont::clearElementBold()
extern "C" Q_DECL_EXPORT
void ritual_ZN7DomFont16clearElementBoldEv(DomFont *self) {
  self->clearElementBold();
}

//  bool DomFont::elementUnderline() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK7DomFont16elementUnderlineEv(const DomFont *self) {
  return self->elementUnderline();
}

//  void DomFont::setElementUnderline(bool a)
extern "C" Q_DECL_EXPORT
void ritual_ZN7DomFont19setElementUnderlineEb(DomFont *self, bool a) {
  self->setElementUnderline(a);
}

//  bool DomFont::hasElementUnderline() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK7DomFont19hasElementUnderlineEv(const DomFont *self) {
  return self->hasElementUnderline();
}

//  void DomFont::clearElementUnderline()
extern "C" Q_DECL_EXPORT
void ritual_ZN7DomFont21clearElementUnderlineEv(DomFont *self) {
  self->clearElementUnderline();
}

//  bool DomFont::elementStrikeOut() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK7DomFont16elementStrikeOutEv(const DomFont *self) {
  return self->elementStrikeOut();
}

//  void DomFont::setElementStrikeOut(bool a)
extern "C" Q_DECL_EXPORT
void ritual_ZN7DomFont19setElementStrikeOutEb(DomFont *self, bool a) {
  self->setElementStrikeOut(a);
}

//  bool DomFont::hasElementStrikeOut() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK7DomFont19hasElementStrikeOutEv(const DomFont *self) {
  return self->hasElementStrikeOut();
}

//  void DomFont::clearElementStrikeOut()
extern "C" Q_DECL_EXPORT
void ritual_ZN7DomFont21clearElementStrikeOutEv(DomFont *self) {
  self->clearElementStrikeOut();
}

//  bool DomFont::elementAntialiasing() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK7DomFont19elementAntialiasingEv(const DomFont *self) {
  return self->elementAntialiasing();
}

//  void DomFont::setElementAntialiasing(bool a)
extern "C" Q_DECL_EXPORT
void ritual_ZN7DomFont22setElementAntialiasingEb(DomFont *self, bool a) {
  self->setElementAntialiasing(a);
}

//  bool DomFont::hasElementAntialiasing() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK7DomFont22hasElementAntialiasingEv(const DomFont *self) {
  return self->hasElementAntialiasing();
}

//  void DomFont::clearElementAntialiasing()
extern "C" Q_DECL_EXPORT
void ritual_ZN7DomFont24clearElementAntialiasingEv(DomFont *self) {
  self->clearElementAntialiasing();
}

//  QString DomFont::elementStyleStrategy() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK7DomFont20elementStyleStrategyEv(const DomFont *self) {
  return new QString(self->elementStyleStrategy());
}

//  void DomFont::setElementStyleStrategy(const QString &a)
extern "C" Q_DECL_EXPORT
void ritual_ZN7DomFont23setElementStyleStrategyERK7QString(
    DomFont *self,
    const QString *a) {
  self->setElementStyleStrategy(*a);
}

//  bool DomFont::hasElementStyleStrategy() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK7DomFont23hasElementStyleStrategyEv(const DomFont *self) {
  return self->hasElementStyleStrategy();
}

//  void DomFont::clearElementStyleStrategy()
extern "C" Q_DECL_EXPORT
void ritual_ZN7DomFont25clearElementStyleStrategyEv(DomFont *self) {
  self->clearElementStyleStrategy();
}

//  bool DomFont::elementKerning() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK7DomFont14elementKerningEv(const DomFont *self) {
  return self->elementKerning();
}

//  void DomFont::setElementKerning(bool a)
extern "C" Q_DECL_EXPORT
void ritual_ZN7DomFont17setElementKerningEb(DomFont *self, bool a) {
  self->setElementKerning(a);
}

//  bool DomFont::hasElementKerning() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK7DomFont17hasElementKerningEv(const DomFont *self) {
  return self->hasElementKerning();
}

//  void DomFont::clearElementKerning()
extern "C" Q_DECL_EXPORT
void ritual_ZN7DomFont19clearElementKerningEv(DomFont *self) {
  self->clearElementKerning();
}

//  QString DomFont::elementHintingPreference() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK7DomFont24elementHintingPreferenceEv(
    const DomFont *self) {
  return new QString(self->elementHintingPreference());
}

//  void DomFont::setElementHintingPreference(const QString &a)
extern "C" Q_DECL_EXPORT
void ritual_ZN7DomFont27setElementHintingPreferenceERK7QString(
    DomFont *self,
    const QString *a) {
  self->setElementHintingPreference(*a);
}

//  bool DomFont::hasElementHintingPreference() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK7DomFont27hasElementHintingPreferenceEv(const DomFont *self) {
  return self->hasElementHintingPreference();
}

//  void DomFont::clearElementHintingPreference()
extern "C" Q_DECL_EXPORT
void ritual_ZN7DomFont29clearElementHintingPreferenceEv(DomFont *self) {
  self->clearElementHintingPreference();
}

//  QString DomFont::elementFontWeight() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK7DomFont17elementFontWeightEv(const DomFont *self) {
  return new QString(self->elementFontWeight());
}

//  void DomFont::setElementFontWeight(const QString &a)
extern "C" Q_DECL_EXPORT
void ritual_ZN7DomFont20setElementFontWeightERK7QString(
    DomFont *self,
    const QString *a) {
  self->setElementFontWeight(*a);
}

//  bool DomFont::hasElementFontWeight() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK7DomFont20hasElementFontWeightEv(const DomFont *self) {
  return self->hasElementFontWeight();
}

//  void DomFont::clearElementFontWeight()
extern "C" Q_DECL_EXPORT
void ritual_ZN7DomFont22clearElementFontWeightEv(DomFont *self) {
  self->clearElementFontWeight();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member uint DomFont::m_children
extern "C" Q_DECL_EXPORT
uint ritual_get_7DomFont10m_children(DomFont *self) {
  return self->m_children;
}

//  writes the data member uint DomFont::m_children
extern "C" Q_DECL_EXPORT
void ritual_set_7DomFont10m_children(DomFont *self, uint value) {
  self->m_children = value;
}

//  reads the data member QString DomFont::m_family
extern "C" Q_DECL_EXPORT
QString *ritual_get_7DomFont8m_family(DomFont *self) {
  return new QString(self->m_family);
}

//  writes the data member QString DomFont::m_family
extern "C" Q_DECL_EXPORT
void ritual_set_7DomFont8m_family(DomFont *self, const QString *value) {
  self->m_family = *value;
}

//  reads the data member int DomFont::m_pointSize
extern "C" Q_DECL_EXPORT
int ritual_get_7DomFont11m_pointSize(DomFont *self) {
  return self->m_pointSize;
}

//  writes the data member int DomFont::m_pointSize
extern "C" Q_DECL_EXPORT
void ritual_set_7DomFont11m_pointSize(DomFont *self, int value) {
  self->m_pointSize = value;
}

//  reads the data member int DomFont::m_weight
extern "C" Q_DECL_EXPORT
int ritual_get_7DomFont8m_weight(DomFont *self) {
  return self->m_weight;
}

//  writes the data member int DomFont::m_weight
extern "C" Q_DECL_EXPORT
void ritual_set_7DomFont8m_weight(DomFont *self, int value) {
  self->m_weight = value;
}

//  reads the data member bool DomFont::m_italic
extern "C" Q_DECL_EXPORT
bool ritual_get_7DomFont8m_italic(DomFont *self) {
  return self->m_italic;
}

//  writes the data member bool DomFont::m_italic
extern "C" Q_DECL_EXPORT
void ritual_set_7DomFont8m_italic(DomFont *self, bool value) {
  self->m_italic = value;
}

//  reads the data member bool DomFont::m_bold
extern "C" Q_DECL_EXPORT
bool ritual_get_7DomFont6m_bold(DomFont *self) {
  return self->m_bold;
}

//  writes the data member bool DomFont::m_bold
extern "C" Q_DECL_EXPORT
void ritual_set_7DomFont6m_bold(DomFont *self, bool value) {
  self->m_bold = value;
}

//  reads the data member bool DomFont::m_underline
extern "C" Q_DECL_EXPORT
bool ritual_get_7DomFont11m_underline(DomFont *self) {
  return self->m_underline;
}

//  writes the data member bool DomFont::m_underline
extern "C" Q_DECL_EXPORT
void ritual_set_7DomFont11m_underline(DomFont *self, bool value) {
  self->m_underline = value;
}

//  reads the data member bool DomFont::m_strikeOut
extern "C" Q_DECL_EXPORT
bool ritual_get_7DomFont11m_strikeOut(DomFont *self) {
  return self->m_strikeOut;
}

//  writes the data member bool DomFont::m_strikeOut
extern "C" Q_DECL_EXPORT
void ritual_set_7DomFont11m_strikeOut(DomFont *self, bool value) {
  self->m_strikeOut = value;
}

//  reads the data member bool DomFont::m_antialiasing
extern "C" Q_DECL_EXPORT
bool ritual_get_7DomFont14m_antialiasing(DomFont *self) {
  return self->m_antialiasing;
}

//  writes the data member bool DomFont::m_antialiasing
extern "C" Q_DECL_EXPORT
void ritual_set_7DomFont14m_antialiasing(DomFont *self, bool value) {
  self->m_antialiasing = value;
}

//  reads the data member QString DomFont::m_styleStrategy
extern "C" Q_DECL_EXPORT
QString *ritual_get_7DomFont15m_styleStrategy(DomFont *self) {
  return new QString(self->m_styleStrategy);
}

//  writes the data member QString DomFont::m_styleStrategy
extern "C" Q_DECL_EXPORT
void ritual_set_7DomFont15m_styleStrategy(
    DomFont *self,
    const QString *value) {
  self->m_styleStrategy = *value;
}

//  reads the data member bool DomFont::m_kerning
extern "C" Q_DECL_EXPORT
bool ritual_get_7DomFont9m_kerning(DomFont *self) {
  return self->m_kerning;
}

//  writes the data member bool DomFont::m_kerning
extern "C" Q_DECL_EXPORT
void ritual_set_7DomFont9m_kerning(DomFont *self, bool value) {
  self->m_kerning = value;
}

//  reads the data member QString DomFont::m_hintingPreference
extern "C" Q_DECL_EXPORT
QString *ritual_get_7DomFont19m_hintingPreference(DomFont *self) {
  return new QString(self->m_hintingPreference);
}

//  writes the data member QString DomFont::m_hintingPreference
extern "C" Q_DECL_EXPORT
void ritual_set_7DomFont19m_hintingPreference(
    DomFont *self,
    const QString *value) {
  self->m_hintingPreference = *value;
}

//  reads the data member QString DomFont::m_fontWeight
extern "C" Q_DECL_EXPORT
QString *ritual_get_7DomFont12m_fontWeight(DomFont *self) {
  return new QString(self->m_fontWeight);
}

//  writes the data member QString DomFont::m_fontWeight
extern "C" Q_DECL_EXPORT
void ritual_set_7DomFont12m_fontWeight(DomFont *self, const QString *value) {
  self->m_fontWeight = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of DomFont, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_DomFont() {
  return new QMetaType(QMetaType::fromType<DomFont>());
}
