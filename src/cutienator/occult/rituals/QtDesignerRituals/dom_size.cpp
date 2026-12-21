//  Written by hand on 2026-12-21 by tmp/keep/eldritch/dom/dom_script.py
//  (his word "script"): the rituals of DomSize, a class of Qt
//  Designer's private header 'ui4_p.h', which QFormBuilder hands to
//  a program; see bin/dev_tooling/by_hand.txt.
#include <QtCore/qlist.h>
#include <QtCore/qstring.h>
#include <QtCore/qstringlist.h>
#include <QtCore/qxmlstream.h>
#include <QtDesigner/private/ui4_p.h>

//  DomSize::DomSize()
extern "C" Q_DECL_EXPORT
DomSize *ritual_cute_dom_size_new() {
  return new DomSize();
}

//  DomSize::~DomSize()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_size_delete(DomSize *self) {
  delete self;
}

//  void DomSize::read(QXmlStreamReader &reader)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_size_read(DomSize *self, QXmlStreamReader *reader) {
  self->read(*reader);
}

//  void DomSize::write(QXmlStreamWriter &writer, const QString &tagName = QString()) const
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_size_write(
    const DomSize *self,
    QXmlStreamWriter *writer,
    const QString *tagName) {
  self->write(*writer, *tagName);
}

//  int DomSize::elementWidth() const
extern "C" Q_DECL_EXPORT
int ritual_cute_dom_size_elementWidth(const DomSize *self) {
  return self->elementWidth();
}

//  void DomSize::setElementWidth(int a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_size_setElementWidth(DomSize *self, int a) {
  self->setElementWidth(a);
}

//  bool DomSize::hasElementWidth() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_size_hasElementWidth(const DomSize *self) {
  return self->hasElementWidth();
}

//  void DomSize::clearElementWidth()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_size_clearElementWidth(DomSize *self) {
  self->clearElementWidth();
}

//  int DomSize::elementHeight() const
extern "C" Q_DECL_EXPORT
int ritual_cute_dom_size_elementHeight(const DomSize *self) {
  return self->elementHeight();
}

//  void DomSize::setElementHeight(int a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_size_setElementHeight(DomSize *self, int a) {
  self->setElementHeight(a);
}

//  bool DomSize::hasElementHeight() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_size_hasElementHeight(const DomSize *self) {
  return self->hasElementHeight();
}

//  void DomSize::clearElementHeight()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_size_clearElementHeight(DomSize *self) {
  self->clearElementHeight();
}
