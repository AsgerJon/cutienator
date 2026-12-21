//  Written by hand on 2026-12-21 by tmp/keep/eldritch/dom/dom_script.py
//  (his word "script"): the rituals of DomSizeF, a class of Qt
//  Designer's private header 'ui4_p.h', which QFormBuilder hands to
//  a program; see bin/dev_tooling/by_hand.txt.
#include <QtCore/qlist.h>
#include <QtCore/qstring.h>
#include <QtCore/qstringlist.h>
#include <QtCore/qxmlstream.h>
#include <QtDesigner/private/ui4_p.h>

//  DomSizeF::DomSizeF()
extern "C" Q_DECL_EXPORT
DomSizeF *ritual_cute_dom_size_f_new() {
  return new DomSizeF();
}

//  DomSizeF::~DomSizeF()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_size_f_delete(DomSizeF *self) {
  delete self;
}

//  void DomSizeF::read(QXmlStreamReader &reader)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_size_f_read(DomSizeF *self, QXmlStreamReader *reader) {
  self->read(*reader);
}

//  void DomSizeF::write(QXmlStreamWriter &writer, const QString &tagName = QString()) const
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_size_f_write(
    const DomSizeF *self,
    QXmlStreamWriter *writer,
    const QString *tagName) {
  self->write(*writer, *tagName);
}

//  double DomSizeF::elementWidth() const
extern "C" Q_DECL_EXPORT
double ritual_cute_dom_size_f_elementWidth(const DomSizeF *self) {
  return self->elementWidth();
}

//  void DomSizeF::setElementWidth(double a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_size_f_setElementWidth(DomSizeF *self, double a) {
  self->setElementWidth(a);
}

//  bool DomSizeF::hasElementWidth() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_size_f_hasElementWidth(const DomSizeF *self) {
  return self->hasElementWidth();
}

//  void DomSizeF::clearElementWidth()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_size_f_clearElementWidth(DomSizeF *self) {
  self->clearElementWidth();
}

//  double DomSizeF::elementHeight() const
extern "C" Q_DECL_EXPORT
double ritual_cute_dom_size_f_elementHeight(const DomSizeF *self) {
  return self->elementHeight();
}

//  void DomSizeF::setElementHeight(double a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_size_f_setElementHeight(DomSizeF *self, double a) {
  self->setElementHeight(a);
}

//  bool DomSizeF::hasElementHeight() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_size_f_hasElementHeight(const DomSizeF *self) {
  return self->hasElementHeight();
}

//  void DomSizeF::clearElementHeight()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_size_f_clearElementHeight(DomSizeF *self) {
  self->clearElementHeight();
}
