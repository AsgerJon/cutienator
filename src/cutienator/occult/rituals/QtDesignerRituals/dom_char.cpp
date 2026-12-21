//  Written by hand on 2026-12-21 by tmp/keep/eldritch/dom/dom_script.py
//  (his word "script"): the rituals of DomChar, a class of Qt
//  Designer's private header 'ui4_p.h', which QFormBuilder hands to
//  a program; see bin/dev_tooling/by_hand.txt.
#include <QtCore/qlist.h>
#include <QtCore/qstring.h>
#include <QtCore/qstringlist.h>
#include <QtCore/qxmlstream.h>
#include <QtDesigner/private/ui4_p.h>

//  DomChar::DomChar()
extern "C" Q_DECL_EXPORT
DomChar *ritual_cute_dom_char_new() {
  return new DomChar();
}

//  DomChar::~DomChar()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_char_delete(DomChar *self) {
  delete self;
}

//  void DomChar::read(QXmlStreamReader &reader)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_char_read(DomChar *self, QXmlStreamReader *reader) {
  self->read(*reader);
}

//  void DomChar::write(QXmlStreamWriter &writer, const QString &tagName = QString()) const
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_char_write(
    const DomChar *self,
    QXmlStreamWriter *writer,
    const QString *tagName) {
  self->write(*writer, *tagName);
}

//  int DomChar::elementUnicode() const
extern "C" Q_DECL_EXPORT
int ritual_cute_dom_char_elementUnicode(const DomChar *self) {
  return self->elementUnicode();
}

//  void DomChar::setElementUnicode(int a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_char_setElementUnicode(DomChar *self, int a) {
  self->setElementUnicode(a);
}

//  bool DomChar::hasElementUnicode() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_char_hasElementUnicode(const DomChar *self) {
  return self->hasElementUnicode();
}

//  void DomChar::clearElementUnicode()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_char_clearElementUnicode(DomChar *self) {
  self->clearElementUnicode();
}
