//  Written by hand on 2026-12-21 by tmp/keep/eldritch/dom/dom_script.py
//  (his word "script"): the rituals of DomFont, a class of Qt
//  Designer's private header 'ui4_p.h', which QFormBuilder hands to
//  a program; see bin/dev_tooling/by_hand.txt.
#include <QtCore/qlist.h>
#include <QtCore/qstring.h>
#include <QtCore/qstringlist.h>
#include <QtCore/qxmlstream.h>
#include <QtDesigner/private/ui4_p.h>

//  DomFont::DomFont()
extern "C" Q_DECL_EXPORT
DomFont *ritual_cute_dom_font_new() {
  return new DomFont();
}

//  DomFont::~DomFont()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_font_delete(DomFont *self) {
  delete self;
}

//  void DomFont::read(QXmlStreamReader &reader)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_font_read(DomFont *self, QXmlStreamReader *reader) {
  self->read(*reader);
}

//  void DomFont::write(QXmlStreamWriter &writer, const QString &tagName = QString()) const
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_font_write(
    const DomFont *self,
    QXmlStreamWriter *writer,
    const QString *tagName) {
  self->write(*writer, *tagName);
}

//  QString DomFont::elementFamily() const
extern "C" Q_DECL_EXPORT
QString *ritual_cute_dom_font_elementFamily(const DomFont *self) {
  return new QString(self->elementFamily());
}

//  void DomFont::setElementFamily(const QString &a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_font_setElementFamily(DomFont *self, const QString *a) {
  self->setElementFamily(*a);
}

//  bool DomFont::hasElementFamily() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_font_hasElementFamily(const DomFont *self) {
  return self->hasElementFamily();
}

//  void DomFont::clearElementFamily()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_font_clearElementFamily(DomFont *self) {
  self->clearElementFamily();
}

//  int DomFont::elementPointSize() const
extern "C" Q_DECL_EXPORT
int ritual_cute_dom_font_elementPointSize(const DomFont *self) {
  return self->elementPointSize();
}

//  void DomFont::setElementPointSize(int a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_font_setElementPointSize(DomFont *self, int a) {
  self->setElementPointSize(a);
}

//  bool DomFont::hasElementPointSize() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_font_hasElementPointSize(const DomFont *self) {
  return self->hasElementPointSize();
}

//  void DomFont::clearElementPointSize()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_font_clearElementPointSize(DomFont *self) {
  self->clearElementPointSize();
}

//  int DomFont::elementWeight() const
extern "C" Q_DECL_EXPORT
int ritual_cute_dom_font_elementWeight(const DomFont *self) {
  return self->elementWeight();
}

//  void DomFont::setElementWeight(int a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_font_setElementWeight(DomFont *self, int a) {
  self->setElementWeight(a);
}

//  bool DomFont::hasElementWeight() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_font_hasElementWeight(const DomFont *self) {
  return self->hasElementWeight();
}

//  void DomFont::clearElementWeight()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_font_clearElementWeight(DomFont *self) {
  self->clearElementWeight();
}

//  bool DomFont::elementItalic() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_font_elementItalic(const DomFont *self) {
  return self->elementItalic();
}

//  void DomFont::setElementItalic(bool a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_font_setElementItalic(DomFont *self, bool a) {
  self->setElementItalic(a);
}

//  bool DomFont::hasElementItalic() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_font_hasElementItalic(const DomFont *self) {
  return self->hasElementItalic();
}

//  void DomFont::clearElementItalic()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_font_clearElementItalic(DomFont *self) {
  self->clearElementItalic();
}

//  bool DomFont::elementBold() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_font_elementBold(const DomFont *self) {
  return self->elementBold();
}

//  void DomFont::setElementBold(bool a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_font_setElementBold(DomFont *self, bool a) {
  self->setElementBold(a);
}

//  bool DomFont::hasElementBold() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_font_hasElementBold(const DomFont *self) {
  return self->hasElementBold();
}

//  void DomFont::clearElementBold()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_font_clearElementBold(DomFont *self) {
  self->clearElementBold();
}

//  bool DomFont::elementUnderline() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_font_elementUnderline(const DomFont *self) {
  return self->elementUnderline();
}

//  void DomFont::setElementUnderline(bool a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_font_setElementUnderline(DomFont *self, bool a) {
  self->setElementUnderline(a);
}

//  bool DomFont::hasElementUnderline() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_font_hasElementUnderline(const DomFont *self) {
  return self->hasElementUnderline();
}

//  void DomFont::clearElementUnderline()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_font_clearElementUnderline(DomFont *self) {
  self->clearElementUnderline();
}

//  bool DomFont::elementStrikeOut() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_font_elementStrikeOut(const DomFont *self) {
  return self->elementStrikeOut();
}

//  void DomFont::setElementStrikeOut(bool a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_font_setElementStrikeOut(DomFont *self, bool a) {
  self->setElementStrikeOut(a);
}

//  bool DomFont::hasElementStrikeOut() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_font_hasElementStrikeOut(const DomFont *self) {
  return self->hasElementStrikeOut();
}

//  void DomFont::clearElementStrikeOut()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_font_clearElementStrikeOut(DomFont *self) {
  self->clearElementStrikeOut();
}

//  bool DomFont::elementAntialiasing() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_font_elementAntialiasing(const DomFont *self) {
  return self->elementAntialiasing();
}

//  void DomFont::setElementAntialiasing(bool a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_font_setElementAntialiasing(DomFont *self, bool a) {
  self->setElementAntialiasing(a);
}

//  bool DomFont::hasElementAntialiasing() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_font_hasElementAntialiasing(const DomFont *self) {
  return self->hasElementAntialiasing();
}

//  void DomFont::clearElementAntialiasing()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_font_clearElementAntialiasing(DomFont *self) {
  self->clearElementAntialiasing();
}

//  QString DomFont::elementStyleStrategy() const
extern "C" Q_DECL_EXPORT
QString *ritual_cute_dom_font_elementStyleStrategy(const DomFont *self) {
  return new QString(self->elementStyleStrategy());
}

//  void DomFont::setElementStyleStrategy(const QString &a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_font_setElementStyleStrategy(
    DomFont *self,
    const QString *a) {
  self->setElementStyleStrategy(*a);
}

//  bool DomFont::hasElementStyleStrategy() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_font_hasElementStyleStrategy(const DomFont *self) {
  return self->hasElementStyleStrategy();
}

//  void DomFont::clearElementStyleStrategy()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_font_clearElementStyleStrategy(DomFont *self) {
  self->clearElementStyleStrategy();
}

//  bool DomFont::elementKerning() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_font_elementKerning(const DomFont *self) {
  return self->elementKerning();
}

//  void DomFont::setElementKerning(bool a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_font_setElementKerning(DomFont *self, bool a) {
  self->setElementKerning(a);
}

//  bool DomFont::hasElementKerning() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_font_hasElementKerning(const DomFont *self) {
  return self->hasElementKerning();
}

//  void DomFont::clearElementKerning()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_font_clearElementKerning(DomFont *self) {
  self->clearElementKerning();
}

//  QString DomFont::elementHintingPreference() const
extern "C" Q_DECL_EXPORT
QString *ritual_cute_dom_font_elementHintingPreference(const DomFont *self) {
  return new QString(self->elementHintingPreference());
}

//  void DomFont::setElementHintingPreference(const QString &a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_font_setElementHintingPreference(
    DomFont *self,
    const QString *a) {
  self->setElementHintingPreference(*a);
}

//  bool DomFont::hasElementHintingPreference() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_font_hasElementHintingPreference(const DomFont *self) {
  return self->hasElementHintingPreference();
}

//  void DomFont::clearElementHintingPreference()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_font_clearElementHintingPreference(DomFont *self) {
  self->clearElementHintingPreference();
}

//  QString DomFont::elementFontWeight() const
extern "C" Q_DECL_EXPORT
QString *ritual_cute_dom_font_elementFontWeight(const DomFont *self) {
  return new QString(self->elementFontWeight());
}

//  void DomFont::setElementFontWeight(const QString &a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_font_setElementFontWeight(
    DomFont *self,
    const QString *a) {
  self->setElementFontWeight(*a);
}

//  bool DomFont::hasElementFontWeight() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_font_hasElementFontWeight(const DomFont *self) {
  return self->hasElementFontWeight();
}

//  void DomFont::clearElementFontWeight()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_font_clearElementFontWeight(DomFont *self) {
  self->clearElementFontWeight();
}
