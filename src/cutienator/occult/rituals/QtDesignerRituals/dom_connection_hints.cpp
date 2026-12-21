//  Written by hand on 2026-12-21 by tmp/keep/eldritch/dom/dom_script.py
//  (his word "script"): the rituals of DomConnectionHints, a class of Qt
//  Designer's private header 'ui4_p.h', which QFormBuilder hands to
//  a program; see bin/dev_tooling/by_hand.txt.
#include <QtCore/qlist.h>
#include <QtCore/qstring.h>
#include <QtCore/qstringlist.h>
#include <QtCore/qxmlstream.h>
#include <QtDesigner/private/ui4_p.h>

//  DomConnectionHints::DomConnectionHints()
extern "C" Q_DECL_EXPORT
DomConnectionHints *ritual_cute_dom_connection_hints_new() {
  return new DomConnectionHints();
}

//  DomConnectionHints::~DomConnectionHints()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_connection_hints_delete(DomConnectionHints *self) {
  delete self;
}

//  void DomConnectionHints::read(QXmlStreamReader &reader)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_connection_hints_read(
    DomConnectionHints *self,
    QXmlStreamReader *reader) {
  self->read(*reader);
}

//  void DomConnectionHints::write(QXmlStreamWriter &writer, const QString &tagName = QString()) const
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_connection_hints_write(
    const DomConnectionHints *self,
    QXmlStreamWriter *writer,
    const QString *tagName) {
  self->write(*writer, *tagName);
}

//  QList<DomConnectionHint *> DomConnectionHints::elementHint() const: how many
extern "C" Q_DECL_EXPORT
int ritual_cute_dom_connection_hints_elementHint_count(
    const DomConnectionHints *self) {
  return int(self->elementHint().size());
}

//  QList<DomConnectionHint *> DomConnectionHints::elementHint() const: one of them
extern "C" Q_DECL_EXPORT
DomConnectionHint *ritual_cute_dom_connection_hints_elementHint_at(
    const DomConnectionHints *self,
    int place) {
  const QList<DomConnectionHint *> list = self->elementHint();
  if (place < 0 || place >= list.size()) return nullptr;
  return list.at(place);
}

//  void DomConnectionHints::setElementHint(const QList<DomConnectionHint *> &a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_connection_hints_setElementHint(
    DomConnectionHints *self,
    DomConnectionHint *const *items,
    int count) {
  QList<DomConnectionHint *> list;
  list.reserve(count);
  for (int place = 0; place < count; ++place)
    list.append(items[place]);
  self->setElementHint(list);
}
