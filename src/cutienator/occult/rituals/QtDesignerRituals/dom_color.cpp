//  Written by hand on 2026-12-21 by tmp/keep/eldritch/dom/dom_script.py
//  (his word "script"): the rituals of DomColor, a class of Qt
//  Designer's private header 'ui4_p.h', which QFormBuilder hands to
//  a program; see bin/dev_tooling/by_hand.txt.
#include <QtCore/qlist.h>
#include <QtCore/qstring.h>
#include <QtCore/qstringlist.h>
#include <QtCore/qxmlstream.h>
#include <QtDesigner/private/ui4_p.h>

//  DomColor::DomColor()
extern "C" Q_DECL_EXPORT
DomColor *ritual_cute_dom_color_new() {
  return new DomColor();
}

//  DomColor::~DomColor()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_color_delete(DomColor *self) {
  delete self;
}

//  void DomColor::read(QXmlStreamReader &reader)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_color_read(DomColor *self, QXmlStreamReader *reader) {
  self->read(*reader);
}

//  void DomColor::write(QXmlStreamWriter &writer, const QString &tagName = QString()) const
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_color_write(
    const DomColor *self,
    QXmlStreamWriter *writer,
    const QString *tagName) {
  self->write(*writer, *tagName);
}

//  bool DomColor::hasAttributeAlpha() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_color_hasAttributeAlpha(const DomColor *self) {
  return self->hasAttributeAlpha();
}

//  int DomColor::attributeAlpha() const
extern "C" Q_DECL_EXPORT
int ritual_cute_dom_color_attributeAlpha(const DomColor *self) {
  return self->attributeAlpha();
}

//  void DomColor::setAttributeAlpha(int a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_color_setAttributeAlpha(DomColor *self, int a) {
  self->setAttributeAlpha(a);
}

//  void DomColor::clearAttributeAlpha()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_color_clearAttributeAlpha(DomColor *self) {
  self->clearAttributeAlpha();
}

//  int DomColor::elementRed() const
extern "C" Q_DECL_EXPORT
int ritual_cute_dom_color_elementRed(const DomColor *self) {
  return self->elementRed();
}

//  void DomColor::setElementRed(int a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_color_setElementRed(DomColor *self, int a) {
  self->setElementRed(a);
}

//  bool DomColor::hasElementRed() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_color_hasElementRed(const DomColor *self) {
  return self->hasElementRed();
}

//  void DomColor::clearElementRed()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_color_clearElementRed(DomColor *self) {
  self->clearElementRed();
}

//  int DomColor::elementGreen() const
extern "C" Q_DECL_EXPORT
int ritual_cute_dom_color_elementGreen(const DomColor *self) {
  return self->elementGreen();
}

//  void DomColor::setElementGreen(int a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_color_setElementGreen(DomColor *self, int a) {
  self->setElementGreen(a);
}

//  bool DomColor::hasElementGreen() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_color_hasElementGreen(const DomColor *self) {
  return self->hasElementGreen();
}

//  void DomColor::clearElementGreen()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_color_clearElementGreen(DomColor *self) {
  self->clearElementGreen();
}

//  int DomColor::elementBlue() const
extern "C" Q_DECL_EXPORT
int ritual_cute_dom_color_elementBlue(const DomColor *self) {
  return self->elementBlue();
}

//  void DomColor::setElementBlue(int a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_color_setElementBlue(DomColor *self, int a) {
  self->setElementBlue(a);
}

//  bool DomColor::hasElementBlue() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_color_hasElementBlue(const DomColor *self) {
  return self->hasElementBlue();
}

//  void DomColor::clearElementBlue()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_color_clearElementBlue(DomColor *self) {
  self->clearElementBlue();
}
