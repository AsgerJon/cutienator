//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qdrawhelper_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtGui/6.12.0/QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/6.12.0/QtGui/private/qdrawhelper_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  IntermediateBuffer::~IntermediateBuffer()
extern "C" Q_DECL_EXPORT
void ritual_ZN18IntermediateBufferD1Ev(IntermediateBuffer *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  IntermediateBuffer::IntermediateBuffer()
extern "C" Q_DECL_EXPORT
IntermediateBuffer *ritual_ZN18IntermediateBufferC1Ev() {
  return new IntermediateBuffer();
}

//  IntermediateBuffer::IntermediateBuffer(const IntermediateBuffer &other)
extern "C" Q_DECL_EXPORT
IntermediateBuffer *ritual_ZN18IntermediateBufferC1ERKS_(
    const IntermediateBuffer *other) {
  return new IntermediateBuffer(*other);
}
