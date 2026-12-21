//  Written by hand on 2026-12-21 by tmp/keep/eldritch/dom/dom_script.py
//  (his word "script"): the rituals of DomSpacer, a class of Qt
//  Designer's private header 'ui4_p.h', which QFormBuilder hands to
//  a program; see bin/dev_tooling/by_hand.txt.
#include <QtCore/qlist.h>
#include <QtCore/qstring.h>
#include <QtCore/qstringlist.h>
#include <QtCore/qxmlstream.h>
#include <QtDesigner/private/ui4_p.h>

//  DomSpacer::DomSpacer()
extern "C" Q_DECL_EXPORT
DomSpacer *ritual_cute_dom_spacer_new() {
  return new DomSpacer();
}

//  DomSpacer::~DomSpacer()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_spacer_delete(DomSpacer *self) {
  delete self;
}

//  void DomSpacer::read(QXmlStreamReader &reader)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_spacer_read(DomSpacer *self, QXmlStreamReader *reader) {
  self->read(*reader);
}

//  void DomSpacer::write(QXmlStreamWriter &writer, const QString &tagName = QString()) const
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_spacer_write(
    const DomSpacer *self,
    QXmlStreamWriter *writer,
    const QString *tagName) {
  self->write(*writer, *tagName);
}

//  bool DomSpacer::hasAttributeName() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_spacer_hasAttributeName(const DomSpacer *self) {
  return self->hasAttributeName();
}

//  QString DomSpacer::attributeName() const
extern "C" Q_DECL_EXPORT
QString *ritual_cute_dom_spacer_attributeName(const DomSpacer *self) {
  return new QString(self->attributeName());
}

//  void DomSpacer::setAttributeName(const QString &a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_spacer_setAttributeName(
    DomSpacer *self,
    const QString *a) {
  self->setAttributeName(*a);
}

//  void DomSpacer::clearAttributeName()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_spacer_clearAttributeName(DomSpacer *self) {
  self->clearAttributeName();
}

//  QList<DomProperty *> DomSpacer::elementProperty() const: how many
extern "C" Q_DECL_EXPORT
int ritual_cute_dom_spacer_elementProperty_count(const DomSpacer *self) {
  return int(self->elementProperty().size());
}

//  QList<DomProperty *> DomSpacer::elementProperty() const: one of them
extern "C" Q_DECL_EXPORT
DomProperty *ritual_cute_dom_spacer_elementProperty_at(
    const DomSpacer *self,
    int place) {
  const QList<DomProperty *> list = self->elementProperty();
  if (place < 0 || place >= list.size()) return nullptr;
  return list.at(place);
}

//  void DomSpacer::setElementProperty(const QList<DomProperty *> &a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_spacer_setElementProperty(
    DomSpacer *self,
    DomProperty *const *items,
    int count) {
  QList<DomProperty *> list;
  list.reserve(count);
  for (int place = 0; place < count; ++place)
    list.append(items[place]);
  self->setElementProperty(list);
}
